import os

ENTRY = (
    "At two in the morning a stranger at the pharmacy let me go first "
    "because my baby was crying, then quietly paid for the fever medicine "
    "while I was finding my wallet, and left before the crying stopped."
)


def check_gate(text):
    # Gate: UTF-8 text of 1 to 280 characters, one sentence, no links.
    assert 1 <= len(text) <= 280, "entry length out of gate"
    assert text.strip(), "entry is only white space"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "http" not in text and "www." not in text, "no links allowed"


def main():
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
