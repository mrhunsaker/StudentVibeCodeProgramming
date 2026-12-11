"use strict";

const form = document.querySelector("#reading-form");
const titleInput = document.querySelector("#reading-title");
const minutesInput = document.querySelector("#minutes");
const noteInput = document.querySelector("#reading-note");
const titleError = document.querySelector("#title-error");
const minutesError = document.querySelector("#minutes-error");
const statusMessage = document.querySelector("#form-status");
const sessionsList = document.querySelector("#sessions-list");
const emptyMessage = document.querySelector("#empty-message");

function showFieldError(input, target, message) {
  target.textContent = message;
  target.hidden = message.length === 0;
  if (message) {
    input.setAttribute("aria-invalid", "true");
  } else {
    input.removeAttribute("aria-invalid");
  }
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  statusMessage.textContent = "";

  const title = titleInput.value.trim();
  const minutes = Number(minutesInput.value);
  const note = noteInput.value.trim();

  if (!title) {
    showFieldError(titleInput, titleError, "Enter a book or text title.");
    showFieldError(minutesInput, minutesError, "");
    titleInput.focus();
    return;
  }
  showFieldError(titleInput, titleError, "");

  if (!minutesInput.value || !Number.isInteger(minutes) || minutes < 1 || minutes > 600) {
    showFieldError(minutesInput, minutesError, "Enter a whole number of minutes from 1 through 600.");
    minutesInput.focus();
    return;
  }
  showFieldError(minutesInput, minutesError, "");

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
