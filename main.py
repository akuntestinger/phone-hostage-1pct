import os

ENTRY = "I'm at 1% and taking hostages: plug me in now, or the boarding pass, the 2FA code, and your unsent 'we need to talk' die with me."


def main():
    # Gate guard: the entry must stay within the 1-140 character limit.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
