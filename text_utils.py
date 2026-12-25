from pathlib import Path

def string_length(text):
    return len(text)

def save_text(text, filename):
    Path(filename).write_bytes(text.encode("utf-8"))