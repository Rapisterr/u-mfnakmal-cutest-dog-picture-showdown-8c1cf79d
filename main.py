"""Cutest Dog Picture Showdown -- entry 1.

Copies the AI-generated cute dog picture (dog.png, authored in this
repository) to /output/entry.png, the path the house judge reads.
Deterministic: no network, no randomness, no timestamps.
"""

import hashlib
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "dog.png"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.png"
    shutil.copyfile(source, target)
    # Verify the copy is exact, then report what the judge will see.
    source_bytes = source.read_bytes()
    target_bytes = target.read_bytes()
    assert source_bytes == target_bytes, "entry.png differs from dog.png"
    digest = hashlib.sha256(target_bytes).hexdigest()
    print(f"entry.png: {len(target_bytes)} bytes, sha256 {digest}")


if __name__ == "__main__":
    main()
