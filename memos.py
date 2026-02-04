import uuid
import sqlite3


def create_note(con: sqlite3.Connection, creator_id: str, note: str):
    con.execute(
        "INSERT INTO memo (uid, creator_id, content) VALUES (?, ?, ?)",
        (str(uuid.uuid4()), creator_id, note),
    )


def checked(is_checked: bool) -> str:
    if is_checked:
        return "[x]"

    return "[ ]"


def convert_keep_to_markdown(note: dict) -> str:
    title = ""
    content = ""

    if note["title"] != "":
        title = f"# {note['title']}"

    if note.get("textContent", "") != "":
        content = note["textContent"]
    elif note.get("listContent", "") != "":
        content = ""
        for item in note["listContent"]:
            content += f"- {checked(item['isChecked'])} {item['text']}\n"

    if title == "":
        return content

    return f"{title}\n\n{content}"


def import_google_keep_notes(db_path: str, memo_id: str, data: list) -> int:
    with sqlite3.connect(db_path) as con:
        for note in data:
            markdown = convert_keep_to_markdown(note)
            create_note(con, memo_id, markdown)

        con.commit()

    return len(data)
