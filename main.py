import os
from pathlib import Path

JOKE = "I put a bell on my cat to track him, and now he rings for room service."

if __name__ == "__main__":
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ("output" if os.name == "nt" else "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((JOKE + "\n").encode("utf-8"))
    print(JOKE)
