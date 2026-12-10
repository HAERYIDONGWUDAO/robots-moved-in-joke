"""The Robots Moved In: one-line joke entry.

Revision: the joke works by escalation -- vacuum, kettle, smart lock --
each appliance claiming a more human role, ending on the lock that
decides whether the narrator still lives there at all.
"""
from pathlib import Path
ENTRY = 'Our vacuum now schedules family meetings, the kettle judges my tea, and I only live here because the smart lock still recognizes my face.'
LIMIT = 200
assert ENTRY.strip()
assert len(ENTRY) <= LIMIT, len(ENTRY)
assert "\n" not in ENTRY
def main():
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
# Entry gate validated above before writing /output/entry.txt.
if __name__ == "__main__":
    assert ENTRY.strip() and "\n" not in ENTRY.strip()
    main()
