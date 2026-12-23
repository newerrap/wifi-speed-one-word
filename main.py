"""make.fun bounty entry: one unforgettable word for your Wi-Fi speed."""
import os

ENTRY_TEXT = "Glaciation \u2014 your cursor just started forming ice ages."

MAX_TOTAL_LEN = 180
MAX_NOTE_WORDS = 8
MAX_NOTE_CHARS = 100


def split_entry(text):
    """Split 'Word \u2014 note.' into (word, note)."""
    sep = "\u2014"
    assert sep in text, "Entry must use an em dash separator"
    word_part, note_part = text.split(sep, 1)
    return word_part.strip(), note_part.strip()


def validate_entry(text):
    assert len(text) <= MAX_TOTAL_LEN, f"Entry too long: {len(text)} > {MAX_TOTAL_LEN}"
    word, note = split_entry(text)
    assert len(word) > 0, "Missing word"
    assert len(note) > 0, "Missing note"
    note_words = note.rstrip(".").split()
    assert len(note_words) <= MAX_NOTE_WORDS, f"Note too many words: {len(note_words)} > {MAX_NOTE_WORDS}"
    assert len(note) <= MAX_NOTE_CHARS, f"Note too long: {len(note)} > {MAX_NOTE_CHARS}"
    return True


def write_entry(path="/output/entry.txt"):
    validate_entry(ENTRY_TEXT)
    out_dir = os.path.dirname(path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    p = write_entry()
    print(f"Wrote entry to {p}")
    print(ENTRY_TEXT)
