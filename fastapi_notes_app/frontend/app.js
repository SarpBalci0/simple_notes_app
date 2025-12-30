const API_URL = "/notes";
const noteContent = document.getElementById("note-content");
const addNoteBtn = document.getElementById("add-note");
const noteList = document.getElementById("note-list")

function renderNotes(notes) {
  noteList.innerHTML = "";
  for (const note of notes) {
    const li = document.createElement("li");
    li.textContent = note.content;
    noteList.appendChild(li);
  }
}

async function fetchNotes() {
  try {
    const res = await fetch(API_URL);
    if (!res.ok) throw new Error("Failed to fetch notes");
    const notes = await res.json();
    renderNotes(notes);
  } catch (err) {
    console.error(err);
  }
}

async function addNote() {
  const content = noteContent.value;
  if (!content) return;
  try {
    const res = await fetch(API_URL, {method: "POST", headers: {"Content-Type": "application/json",}, body: JSON.stringify({ content }),});
    if (!res.ok) throw new Error("Failed to add note");
    noteContent.value = "";
    fetchNotes();
  } catch (err) {
    console.error(err);
  }
}

async function deleteNote(id) {
  try {
    const res = await fetch(`${API_URL}/${id}`, {method: "DELETE",});
    if (!res.ok) throw new Error("Failed to delete note");
    fetchNotes();
  } catch (err) {
    console.error(err);
  }
}

addNoteBtn.addEventListener("click", addNote);

fetchNotes()
