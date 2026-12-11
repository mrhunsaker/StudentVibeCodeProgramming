"use strict";

const form = document.querySelector("#reading-form");
const titleInput = document.querySelector("#reading-title");
const minutesInput = document.querySelector("#minutes");
const noteInput = document.querySelector("#reading-note");
const titleError = document.querySelector("#title-error");
const statusMessage = document.querySelector("#form-status");
const sessionsList = document.querySelector("#sessions-list");
const emptyMessage = document.querySelector("#empty-message");

function showTitleError(message) {
  titleError.textContent = message;
  titleError.hidden = message.length === 0;
  if (message) {
    titleInput.setAttribute("aria-invalid", "true");
  } else {
    titleInput.removeAttribute("aria-invalid");
  }
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  statusMessage.textContent = "";

  const title = titleInput.value.trim();
  const minutes = Number(minutesInput.value);
  const note = noteInput.value.trim();

  if (!title) {
    showTitleError("Enter a book or text title.");
    titleInput.focus();
    return;
  }
  showTitleError("");

  if (!minutesInput.value || !Number.isInteger(minutes) || minutes < 1 || minutes > 600) {
    statusMessage.textContent = "Enter a whole number of minutes from 1 through 600.";
    minutesInput.focus();
    return;
  }

  const item = document.createElement("li");
  const summary = document.createElement("p");
  summary.textContent = title + " — " + minutes + " minutes";
  item.append(summary);

  if (note) {
    const noteText = document.createElement("p");
    noteText.textContent = "Note: " + note;
    item.append(noteText);
  }

  sessionsList.append(item);
  emptyMessage.hidden = true;
  form.reset();
  titleInput.focus();
  statusMessage.textContent = "Reading session added. Total sessions: " + sessionsList.children.length + ".";
});
