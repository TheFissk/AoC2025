"""Check your Rust answers against Peter Norvig's 2025 Python solutions.

Usage:
    uv run --group reference reference/check.py 1     (or: just check 1)

Runs Norvig's solution for that day on YOUR input (data/inputs/NN.txt),
runs your Rust binary on the same input, and compares the two.
The reference code lives in Advent_2025.py / AdventUtils.py (unmodified
code cells from github.com/norvig/pytudes); this script just runs the
cells for one day, skipping the ones that only draw plots.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")  # plots render off-screen, never open windows

HERE = Path(__file__).parent
ROOT = HERE.parent

# Notebook cell numbers belonging to each day (see "# ---- cell N" markers).
DAY_CELLS = {
    1: range(4, 15),
    2: range(17, 31),
    3: range(33, 44),
    4: range(45, 56),
    5: range(59, 68),
    6: range(69, 81),
    7: range(82, 89),
    8: range(90, 99),
    9: range(100, 116),
    10: range(124, 143),
    11: range(144, 152),
    12: range(153, 168),
}
SKIP_CELLS = {57, 106, 111, 117, 119, 121}  # plots and slow demos only


def cells(path: Path) -> dict[int, str]:
    parts = re.split(r"^# ---- cell (\d+)\n", path.read_text(), flags=re.M)
    return {int(n): code for n, code in zip(parts[1::2], parts[2::2])}


def reference_answers(day: int) -> dict[int, object]:
    ns: dict = {}
    for code in cells(HERE / "AdventUtils.py").values():
        exec(code, ns)

    # Read your input instead of Norvig's, and don't print input previews.
    ns["get_text"] = lambda d: d if isinstance(d, str) else (
        ROOT / "data" / "inputs" / f"{d:02d}.txt").read_text()
    original_parse = ns["parse"]
    ns["parse"] = lambda *a, **kw: original_parse(*a, **{**kw, "show": 0})

    # Record what the code computes instead of comparing to Norvig's answers.
    results: dict[int, object] = {}
    ns["answer"] = lambda puzzle, solution, code: results.__setitem__(
        round(puzzle * 10) % 10, code())

    solution_cells = cells(HERE / "Advent_2025.py")
    for n in DAY_CELLS[day]:
        if n in solution_cells and n not in SKIP_CELLS:
            exec(solution_cells[n], ns)
    return results


def rust_answers(day: int) -> dict[int, str] | str:
    proc = subprocess.run(
        ["cargo", "run", "--release", "--quiet", "--bin", f"{day:02d}", "--", "input"],
        cwd=ROOT, capture_output=True, text=True,
    )
    found = {int(p): v.strip() for p, v in re.findall(r"^Part (\d): (.*)$", proc.stdout, re.M)}
    if proc.returncode != 0 and not found:
        return proc.stderr.strip().splitlines()[-1] if proc.stderr.strip() else "failed"
    return found


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit() or int(sys.argv[1]) not in DAY_CELLS:
        sys.exit("usage: check.py DAY   (1-12)")
    day = int(sys.argv[1])
    if not (ROOT / "data" / "inputs" / f"{day:02d}.txt").exists():
        sys.exit(f"No input for day {day}; run `just fetch {day}` first.")

    expected = reference_answers(day)
    mine = rust_answers(day)
    if isinstance(mine, str):
        print(f"Your day {day} didn't run: {mine}")
        mine = {}

    for part in (1, 2):
        want = str(expected.get(part, "?"))
        got = mine.get(part)
        if got is None:
            status = "-  (no output)"
        elif got == want:
            status = "✓  correct"
        else:
            status = "✗  wrong"
        print(f"Part {part}: {status:<16} yours: {got or '-':<18} reference: {want}")


if __name__ == "__main__":
    main()
