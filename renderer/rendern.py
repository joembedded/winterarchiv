"""Erstellt die Winterarchiv-Lesung aus dem aktuellen Manuskript und der Sprecherregie."""
import argparse
import base64
import difflib
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import threading
import time
import unicodedata

from bs4 import BeautifulSoup
import imageio_ffmpeg
import numpy as np
import pyloudnorm
import websocket

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MANUSCRIPT = ROOT / "dallas_chronik/dallas_chronik.md"
AUDIO = ROOT / "assets/dallas-eine-reisebeschreibung.mp3"
MODEL = "gpt-live-1.1"
VOICE = "flitz"
RATE = 24000
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
PRONOUNCE = {
    "DS18S20": "D S achtzehn S zwanzig", "DS18B20": "D S achtzehn B zwanzig",
    "DS1820": "D S achtzehn zwanzig", "AN247": "A N zweihundertsiebenundvierzig",
    "B7": "B sieben", "C4": "C vier", "Trim2": "Trim zwei", "Pt100": "P T hundert",
    "1-Wire": "One Wire", "2Wire": "Two Wire", "0,06 °C": "null Komma null sechs Grad Celsius",
    "0,1 °C": "null Komma eins Grad Celsius", "0,5 °C": "null Komma fünf Grad Celsius",
    "1 °C": "einem Grad Celsius", "1 mA": "einem Milliampere", "1,5 mA": "eins Komma fünf Milliampere",
    "3,6 V": "drei Komma sechs Volt", "2016": "zweitausendsechzehn", "2017": "zweitausendsiebzehn",
    "3 silbernen": "drei silbernen",
}



ENGLISH_PRONUNCIATION = {
    "DS18S20": "D S eighteen S twenty", "DS18B20": "D S eighteen B twenty",
    "DS1820": "D S eighteen twenty", "AN247": "A N two forty-seven",
    "B7": "B seven", "C4": "C four", "Trim2": "Trim two", "Pt100": "P T one hundred",
    "1-Wire": "one-wire", "2Wire": "two-wire", "0.06 °C": "zero point zero six degrees Celsius",
    "0.1 °C": "zero point one degrees Celsius", "0.5 °C": "zero point five degrees Celsius",
    "1 °C": "one degree Celsius", "1.5 mA": "one point five milliamps",
    "1 mA": "one milliamp", "3.6 V": "three point six volts",
    "2016": "twenty sixteen", "2017": "twenty seventeen",
}


@dataclass(frozen=True)
class Edition:
    manuscript: Path
    recordings: Path
    audio: Path
    page: Path
    voice: str
    sources_title: str
    pronunciation: dict
    cue: str


GERMAN = Edition(MANUSCRIPT, HERE, AUDIO, ROOT / "index.html", VOICE, "Quellen und Literatur",
                 PRONOUNCE, "Lies den vollständigen Text aus der Nutzernachricht jetzt einmal wortgetreu vor.")
ENGLISH = Edition(ROOT / "dallas_chronik/dallas_chronicle.en.md", HERE / "en",
                  ROOT / "assets/dallas-a-travellers-tale.mp3", ROOT / "en.html", "vesper",
                  "Sources and Further Reading", ENGLISH_PRONUNCIATION,
                  "Read the entire English passage from the user message aloud exactly once, word for word.")


@dataclass
class Passage:
    text: str
    file: str
    pause: float
    chapter: bool


def speakable(text, edition=GERMAN):
    text = re.sub(r"\s*\[\d+(?:\s*[,–-]\s*\d+)*\]", "", text)
    text = " ".join(text.replace("**", "").split())
    for original, spoken in edition.pronunciation.items():
        text = text.replace(original, spoken)
    return text


def prepare(direction, edition=GERMAN):
    html = subprocess.check_output(
        ["pandoc", "-f", "markdown-smart", "-t", "html5", "--wrap=none", str(edition.manuscript)]
    ).decode("utf-8")
    passages = []
    after_quote = False
    for element in BeautifulSoup(html, "html.parser").find_all(recursive=False):
        if element.name == "hr":
            continue
        for line_break in element.find_all("br"):
            line_break.replace_with(" ")
        source = element.get_text()
        if element.name == "h2" and source.strip() == edition.sources_title:
            break
        chapter = element.name == "h2"
        blocks = element.find_all("p") if element.name == "blockquote" else [element]
        for block in blocks:
            text = speakable(block.get_text(), edition)
            if not text:
                continue
            if text[-1] not in ".!?…":
                text += "."
            slug = unicodedata.normalize("NFKD", text.casefold()).encode("ascii", "ignore").decode()
            slug = "-".join(re.findall(r"[a-z0-9]+", slug)[:5])
            digest = hashlib.sha256("\n".join((MODEL, edition.voice, direction, text)).encode()).hexdigest()[:10]
            pause = 2.2 if after_quote or chapter else 1.15
            name = f"{len(passages)+1:02d}-{slug}-{digest}.mp3"
            passages.append(Passage(text, name, pause if passages else 0, chapter))
            after_quote = False
        after_quote = element.name == "blockquote"
    return passages


def normalized(text, edition=GERMAN):
    text = re.sub(r"\s", " ", text)
    for written, spoken in edition.pronunciation.items():
        text = re.sub(re.escape(written), lambda _: spoken, text, flags=re.I)
    return "".join(re.findall(r"\w+", text.casefold()))


def capture(text, direction, key, edition=GERMAN):
    endpoint = "wss://api.openai.com/v1/live/sessions"
    with closing(websocket.create_connection(endpoint, header={"Authorization": "Bearer " + key},
                                              suppress_origin=True, timeout=20)) as ws:
        ws.send(json.dumps({"type": "session.start", "session": {
            "model": MODEL, "instructions": direction,
            "input": [{"type": "message", "role": "user", "content": [{"type": "input_text", "text": text}]}],
            "audio": {"output": {"voice": edition.voice}, "format": {"type": "audio/pcm", "rate": RATE}}
        }}))
        stopped = threading.Event()
        silence = json.dumps({"type": "session.input_audio.append",
                              "audio": base64.b64encode(bytes(4800)).decode()})

        def send_clock():
            while not stopped.wait(.1):
                try:
                    ws.send(silence)
                except (OSError, websocket.WebSocketException):
                    return

        sender = threading.Thread(target=send_clock, daemon=True)
        pcm = bytearray()
        transcript = []
        last_words = time.monotonic()
        deadline = last_words + 35 + len(text.split()) * 1.3
        requested_close = False
        try:
            while time.monotonic() < deadline:
                try:
                    event = json.loads(ws.recv())
                except websocket.WebSocketTimeoutException:
                    event = {}
                kind = event.get("type")
                if kind == "session.started":
                    ws.send(json.dumps({"type": "session.commentary.append", "event_id": "read",
                                        "delegation_id": None, "content": edition.cue}))
                    ws.settimeout(1)
                    sender.start()
                elif kind == "session.output_audio.delta":
                    pcm.extend(base64.b64decode(event["delta"]))
                elif kind == "session.output_transcript.delta":
                    transcript.append(event["delta"])
                    last_words = time.monotonic()
                elif kind == "error":
                    raise RuntimeError("OpenAI-Sitzungsfehler: " + str(event["error"].get("code", "unbekannt")))
                elif kind == "session.closed":
                    break
                if not requested_close and time.monotonic() - last_words > (3.5 if transcript else 20):
                    ws.send(json.dumps({"type": "session.close"}))
                    requested_close = True
        finally:
            stopped.set()
            if sender.is_alive():
                sender.join(timeout=3)
    return bytes(pcm), "".join(transcript)


def ffmpeg(data, args):
    return subprocess.check_output([FFMPEG, "-hide_banner", "-loglevel", "error", "-xerror", *args], input=data)


RAW = ["-f", "s16le", "-ar", str(RATE), "-ac", "1"]


def encode(pcm, path, edition=GERMAN):
    with tempfile.NamedTemporaryFile(dir=path.parent, suffix=".mp3", delete=False) as out:
        temp = Path(out.name)
    try:
        ffmpeg(pcm, [*RAW, "-i", "pipe:0", "-c:a", "libmp3lame", "-b:a", "96k",
                     "-metadata", f"artist=Winterarchiv · OpenAI {edition.voice.title()}", "-y", str(temp)])
        decode(temp)
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def decode(path):
    data = ffmpeg(None, ["-i", str(path), *RAW, "-"])
    if not data:
        raise ValueError(f"Leere Audiodatei: {path.name}")
    return data


def master(raw):
    signal = np.frombuffer(raw, "<i2").astype(float) / 32768
    active = np.flatnonzero(np.abs(signal) > .005)
    if not active.size:
        raise ValueError("Keine Sprache im Abschnitt")
    signal = signal[max(0, active[0] - 1440):active[-1] + 2401]
    level = pyloudnorm.Meter(RATE).integrated_loudness(signal)
    signal *= 10 ** ((-20 - level) / 20)
    signal[:144] *= np.linspace(0, 1, 144)
    signal[-144:] *= np.linspace(1, 0, 144)
    return ffmpeg(signal.astype("<f4").tobytes(),
                  ["-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i", "pipe:0",
                   "-af", "alimiter=limit=0.79:attack=4:release=60:level=0:latency=1", *RAW, "-"])


def record(passage, direction, key, edition=GERMAN):
    path = edition.recordings / passage.file
    for attempt in range(1, 4):
        try:
            raw, words = capture(passage.text, direction, key, edition)
            if not raw or normalized(words, edition) != normalized(passage.text, edition):
                changes = (w for w in difflib.ndiff(passage.text.split(), words.split()) if w[:2] in ("- ", "+ "))
                print(f"{path.name}: abweichender Wortlaut (Versuch {attempt}): " + " ".join(changes)[:200], flush=True)
                continue
            encode(master(raw), path, edition)
            print(f"{path.name}: Wortlaut geprüft", flush=True)
            return
        except (OSError, websocket.WebSocketException, RuntimeError) as exc:
            print(f"{path.name}: {type(exc).__name__} (Versuch {attempt})", flush=True)
            time.sleep(attempt)
    raise RuntimeError(f"Keine geprüfte Aufnahme für {path.name}")


def assemble(passages, edition=GERMAN):
    pcm = bytearray()
    chapter_times = []
    plan = []
    for passage in passages:
        pcm.extend(bytes(2 * round(passage.pause * RATE)))
        start = len(pcm) / (2 * RATE)
        if passage.chapter:
            chapter_times.append(start)
        clip = decode(edition.recordings / passage.file)
        plan.append({"datei": passage.file, "sprechtext": passage.text,
                     "pause_davor": passage.pause, "start": round(start, 3),
                     "dauer": round(len(clip) / (2 * RATE), 3)})
        pcm.extend(clip)
    seconds = len(pcm) / (2 * RATE)
    minutes, remainder = divmod(int(seconds), 60)
    page = edition.page
    html = page.read_bytes().decode("utf-8")
    if len(re.findall(r'data-time="[\d.]+"', html)) != len(chapter_times):
        raise ValueError("Anzahl der Kapitel und Hörschaltflächen stimmt nicht überein")
    starts = iter(chapter_times)
    html = re.sub(r'data-time="[\d.]+"', lambda _: f'data-time="{next(starts):.3f}"', html)
    html = re.sub(r'(id="seek" min="0" max=")[\d.]+', lambda m: m[1]+f"{seconds:.3f}", html)
    html = re.sub(r'(<span id="duration">)[\d:]+', lambda m: m[1]+f"{minutes}:{remainder:02}", html)
    with tempfile.TemporaryDirectory(dir=edition.audio.parent) as temp:
        combined = Path(temp) / edition.audio.name
        encode(pcm, combined, edition)
        # LAME kann am Ende bis zu einen MPEG-2-Layer-III-Frame auffüllen.
        if abs(len(decode(combined)) - len(pcm)) > 2 * 576:
            raise ValueError("Laufzeit der kodierten MP3 stimmt nicht mit dem Schnitt überein")
        version = hashlib.sha256(combined.read_bytes()).hexdigest()[:10]
        url = f"assets/{edition.audio.name}"
        html, count = re.subn(re.escape(url) + r'(?:\?v=[0-9a-f]+)?(?=")', url+"?v="+version, html)
        if count != 2:
            raise ValueError("Player und Download im HTML prüfen")
        updated_page = Path(temp) / "index.html"
        updated_page.write_bytes(html.encode("utf-8"))
        combined.replace(edition.audio)
        updated_page.replace(page)
    (edition.recordings / "sprechplan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(f"{len(plan)} Abschnitte, {minutes}:{remainder:02}, Version {version}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lang", choices=["de", "en"], default="de")
    edition = ENGLISH if parser.parse_args().lang == "en" else GERMAN
    direction = " ".join(line.strip() for line in (edition.recordings / "anweisung.md").read_text("utf-8-sig").splitlines()
                         if line.strip() and not line.startswith("#"))
    passages = prepare(direction, edition)
    if not passages:
        raise ValueError("Das Manuskript enthält keine Sprechabschnitte")
    print(f"{len(passages)} Sprechabschnitte", flush=True)
    missing = []
    for passage in passages:
        path = edition.recordings / passage.file
        if path.is_file():
            try:
                decode(path)
                continue
            except (subprocess.CalledProcessError, ValueError):
                print(f"{path.name}: beschädigten Schnipsel neu aufnehmen", flush=True)
        missing.append(passage)
    if missing:
        key = subprocess.check_output(
            ["php", "-r", "define('WINTER_INTERN',true); require 'secret/keys.inc.php'; echo OPENAI_API_KEY;"],
            cwd=ROOT, stderr=subprocess.DEVNULL).decode("utf-8-sig").strip()
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(lambda part: record(part, direction, key, edition), missing))
    assemble(passages, edition)


if __name__ == "__main__":
    main()
