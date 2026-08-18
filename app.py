import streamlit as st
import networkx as nx
from pyvis.network import Network

from storage import load_notes, add_note, update_note, delete_note

st.set_page_config(page_title="Second Brain", layout="wide")


def parse_tags(raw):
    return [t.strip() for t in raw.split(",") if t.strip()]


def notes_page():
    st.title("Notes")

    with st.expander("Add a new note"):
        with st.form("add_note_form", clear_on_submit=True):
            title = st.text_input("Title")
            content = st.text_area("Content")
            tags_raw = st.text_input("Tags (comma separated)")
            submitted = st.form_submit_button("Add note")
            if submitted and title.strip():
                add_note(title.strip(), content.strip(), parse_tags(tags_raw))
                st.rerun()

    query = st.text_input("Search notes", "")
    notes = load_notes()

    if query:
        q = query.lower()
        notes = [
            n for n in notes
            if q in n["title"].lower()
            or q in n["content"].lower()
            or any(q in t.lower() for t in n["tags"])
        ]

    st.caption(f"{len(notes)} note(s)")

    for note in notes:
        with st.expander(f"{note['title']}  ·  {', '.join(note['tags'])}"):
            with st.form(f"edit_form_{note['id']}"):
                new_title = st.text_input("Title", value=note["title"], key=f"title_{note['id']}")
                new_content = st.text_area("Content", value=note["content"], key=f"content_{note['id']}")
                new_tags = st.text_input("Tags", value=", ".join(note["tags"]), key=f"tags_{note['id']}")
                col1, col2 = st.columns(2)
                save_clicked = col1.form_submit_button("Save")
                delete_clicked = col2.form_submit_button("Delete")
                if save_clicked:
                    update_note(note["id"], new_title.strip(), new_content.strip(), parse_tags(new_tags))
                    st.rerun()
                if delete_clicked:
                    delete_note(note["id"])
                    st.rerun()


def graph_panel():
    st.subheader("Knowledge Graph")
    notes = load_notes()

    if not notes:
        st.info("No notes yet. Add some notes first.")
        return

    g = nx.Graph()
    for note in notes:
        g.add_node(f"note-{note['id']}", label=note["title"], color="#4C8BF5", title=note["content"])
        for tag in note["tags"]:
            tag_node = f"tag-{tag}"
            g.add_node(tag_node, label=tag, color="#F5A623")
            g.add_edge(f"note-{note['id']}", tag_node)

    net = Network(height="700px", width="100%", bgcolor="#ffffff", font_color="black")
    net.from_nx(g)
    html_path = "data/graph.html"
    net.save_graph(html_path)

    with open(html_path, "r", encoding="utf-8") as f:
        html = f.read()
    st.components.v1.html(html, height=720, scrolling=True)


def mock_reply(user_msg):
    notes = load_notes()
    q = user_msg.lower()
    matches = [
        n for n in notes
        if q in n["title"].lower()
        or q in n["content"].lower()
        or any(q in t.lower() for t in n["tags"])
    ]
    if matches:
        n = matches[0]
        return f"Found a related note: **{n['title']}**\n\n{n['content']}\n\nTags: {', '.join(n['tags'])}"
    return "I couldn't find a related note. Try adding one on the Notes page, or ask about a different topic."


def chat_page():
    st.title("Chat with your Second Brain")
    st.caption("Mock assistant: searches your notes for relevant matches. No live LLM call.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_input = st.chat_input("Ask your second brain...")
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        reply = mock_reply(user_input)
        st.session_state.messages.append({"role": "assistant", "content": reply})
        with st.chat_message("assistant"):
            st.markdown(reply)


content_col, graph_col = st.columns([1, 2])

with content_col:
    page = st.radio("Menu", ["Notes", "Chat"], horizontal=True)
    if page == "Notes":
        notes_page()
    else:
        chat_page()

with graph_col:
    graph_panel()
