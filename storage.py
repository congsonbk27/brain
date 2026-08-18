import json
from pathlib import Path

NOTES_PATH = Path(__file__).parent / "data" / "notes.json"


def load_notes():
    with open(NOTES_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_notes(notes):
    with open(NOTES_PATH, "w", encoding="utf-8") as f:
        json.dump(notes, f, indent=2, ensure_ascii=False)


def next_id(notes):
    return max((n["id"] for n in notes), default=0) + 1


def add_note(title, content, tags):
    notes = load_notes()
    notes.append({
        "id": next_id(notes),
        "title": title,
        "content": content,
        "tags": tags,
    })
    save_notes(notes)


def update_note(note_id, title, content, tags):
    notes = load_notes()
    for n in notes:
        if n["id"] == note_id:
            n["title"] = title
            n["content"] = content
            n["tags"] = tags
            break
    save_notes(notes)


def delete_note(note_id):
    notes = load_notes()
    notes = [n for n in notes if n["id"] != note_id]
    save_notes(notes)
