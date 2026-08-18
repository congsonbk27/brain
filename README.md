# Second Brain (Streamlit Demo)

A demo "second brain" app built with Streamlit: manage notes, visualize them as a knowledge graph, and chat with a mock assistant that searches your notes.

## Features

- **Notes** — add, edit, delete, and search notes (title, content, tags)
- **Knowledge Graph** — auto-generated graph linking notes to their tags, always visible on the right
- **Chat** — mock assistant that searches your notes by keyword and replies with the best match (no live LLM call)

## Layout

- Left column: menu (Notes / Chat) on top, page content below
- Right column: Knowledge Graph, always visible regardless of the selected menu

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
source .venv/bin/activate
streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Project structure

```
app.py           # UI: layout, Notes/Chat pages, graph rendering
storage.py        # JSON read/write helpers for notes
data/notes.json    # Note storage (title, content, tags)
requirements.txt   # Python dependencies
```

## Data

Notes are stored as plain JSON in `data/notes.json`. Each note has:

```json
{
  "id": 1,
  "title": "Note title",
  "content": "Note content",
  "tags": ["tag1", "tag2"]
}
```

The Knowledge Graph is rebuilt from this file on every page render: each note and each tag becomes a node, with an edge between a note and every tag it has.
