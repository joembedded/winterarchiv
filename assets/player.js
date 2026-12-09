"use strict";

const audio = document.getElementById("audio");
const toggle = document.getElementById("toggle");
const hero = document.getElementById("hero-play");
const seek = document.getElementById("seek");
const elapsed = document.getElementById("elapsed");
const duration = document.getElementById("duration");
const statusLine = document.getElementById("status");
const labels = document.documentElement.lang === "en" ? {
  of: "of", pause: "Pause narration", resume: "Continue listening",
  listen: "Listen to the story", pauseAudio: "Pause audiobook", playAudio: "Play audiobook",
  playError: "Playback could not start. Use Download MP3 to open the recording.",
  loadError: "The recording could not be loaded. Use Download MP3 to open the audio file."
} : {
  of: "von", pause: "Lesung pausieren", resume: "Weiterhören",
  listen: "Geschichte anhören", pauseAudio: "Hörbuch pausieren", playAudio: "Hörbuch abspielen",
  playError: "Die Wiedergabe konnte nicht starten. Über den Download kannst du die MP3 direkt öffnen.",
  loadError: "Die MP3 konnte nicht geladen werden. Bitte prüfe die Audiodatei über den Download."
};

function timestamp(seconds) {
  const whole = Math.floor(seconds);
  return Math.floor(whole / 60) + ":" + String(whole % 60).padStart(2, "0");
}

function updateTime() {
  const length = Number.isFinite(audio.duration) ? audio.duration : Number(seek.max);
  const position = audio.currentTime;
  seek.max = length;
  seek.value = position;
  seek.style.setProperty("--played", (position / length * 100) + "%");
  elapsed.textContent = timestamp(position);
  duration.textContent = timestamp(length);
  seek.setAttribute("aria-valuetext", [elapsed.textContent, labels.of, duration.textContent].join(" "));
}

function updateButtons() {
  const playing = !audio.paused && !audio.ended;
  const icon = playing ? "#pause" : "#play";
  hero.querySelector("use").setAttribute("href", icon);
  hero.querySelector("span").textContent = playing ? labels.pause :
    (audio.currentTime > 0 && !audio.ended ? labels.resume : labels.listen);
  toggle.querySelector("use").setAttribute("href", icon);
  toggle.setAttribute("aria-label", playing ? labels.pauseAudio : labels.playAudio);
}

async function startReading() {
  statusLine.textContent = "";
  try {
    await audio.play();
  } catch (error) {
    if (error.name !== "AbortError") {
      statusLine.textContent = labels.playError;
    }
  }
}

function togglePlayback() {
  if (audio.paused || audio.ended) {
    startReading();
  } else {
    audio.pause();
  }
}

hero.addEventListener("click", event => {
  event.preventDefault();
  togglePlayback();
});
toggle.addEventListener("click", togglePlayback);
seek.addEventListener("input", () => {
  audio.currentTime = Number(seek.value);
  updateTime();
});
document.getElementById("speed").addEventListener("change", event => {
  audio.playbackRate = Number(event.target.value);
});
for (const button of document.querySelectorAll(".chapter-play")) {
  button.hidden = false;
  button.addEventListener("click", () => {
    audio.currentTime = Number(button.dataset.time);
    startReading();
  });
}
for (const name of ["loadedmetadata", "durationchange", "timeupdate", "seeked"]) {
  audio.addEventListener(name, updateTime);
}
for (const name of ["play", "pause", "ended"]) {
  audio.addEventListener(name, updateButtons);
}
audio.addEventListener("error", () => {
  statusLine.textContent = labels.loadError;
});
audio.hidden = true;
document.getElementById("controls").hidden = false;
updateTime();
updateButtons();

const chapters = Array.from(document.querySelectorAll(".story section"));
const links = Array.from(document.querySelectorAll(".contents a"));
function markSection() {
  const edge = window.innerHeight * 0.35;
  let active = chapters[0];
  for (const chapter of chapters) {
    if (chapter.getBoundingClientRect().top > edge) break;
    active = chapter;
  }
  for (const link of links) {
    if (link.hash === "#" + active.id) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
}
window.addEventListener("scroll", markSection, {passive: true});
window.addEventListener("resize", markSection);
markSection();
