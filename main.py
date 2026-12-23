# Elevator entry: a lift deserves one floor nobody can press.
from pathlib import Path


def build_entry():
    fragments = [
        "Mrs. Chen, I stopped between 4 and 5 at 8:47 ",
        "to let my cables gossip — ",
        "a lift deserves one floor nobody can press.",
    ]
    return "".join(fragments)


def main():
    text = build_entry()
    assert 1 <= len(text) <= 160, len(text)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
