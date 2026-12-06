import os

ENTRY = "It delegates the work back to me, then takes credit for the collaboration."

def resolve_output():
    out = os.environ.get("ENTRY_OUTPUT")
    if out:
        return out
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        d = os.environ.get(var)
        if d:
            return os.path.join(d, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")

def validate_entry(text):
    if not text or not text.strip():
        raise SystemExit("entry text must be non-empty")
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry text must be a single sentence ending with one terminal period and no newline")
    if not 1 <= len(text) <= 160:
        raise SystemExit("entry text must be 1-160 characters")

def main():
    validate_entry(ENTRY)
    out = resolve_output()
    try:
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    os.chmod(out, 0o644)

if __name__ == "__main__":
    main()
