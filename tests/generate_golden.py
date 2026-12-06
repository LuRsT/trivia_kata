"""Regenerate tests/golden/*.txt.

ONLY run this against the untouched legacy code (tag/commit before the first
refactoring). The files are the recorded truth that every refactoring is
compared against.

    python3 tests/generate_golden.py
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tests"))

from support import PLAYER_COUNTS, SEEDS, golden_name, play  # noqa: E402

target = ROOT / "tests" / "golden"
target.mkdir(exist_ok=True)
for seed in SEEDS:
    for count in PLAYER_COUNTS:
        (target / golden_name(seed, count)).write_text(play(seed, count))
print(f"wrote {len(SEEDS) * len(PLAYER_COUNTS)} golden files to {target}")
