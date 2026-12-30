"""Random patches, applied by Codex itself and read by notmyrule: is the result the same? No model is called.

python tests/codex_patches.py path/to/codex [--from 0] [--to 5000]

Give the program itself, on Windows codex.exe, not codex.cmd. Differences in empty lines only are counted apart.
"""
import argparse
import random
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True
import notmyrule as nmr  # noqa: E402

LINES = ["# Rules", "- Be brief.", "- Be brief", "", "## Never do", "- Delete it", "  - Delete it", "- it\u2019s \u201cok\u201d", "- it's \"ok\"",
         "*** End Patch", "*** End of File", "@@", "- a \u2014 b", "- a - b", "*** Update File: AGENTS.md", "  x ", "\tx", "*** Begin Patch"]
OTHER = ["one", "- Be brief."]


def random_patch(dice, rules):
    patch = ["*** Begin Patch"]
    for _ in range(dice.randint(1, 3)):
        kind, name = dice.random(), dice.choice(["AGENTS.md", "AGENTS.md", "b.md", "c.md"])
        if kind < .15:
            patch += [f"*** Add File: {name}"] + ["+" + dice.choice(LINES) for _ in range(dice.randint(0, 3))]
            continue
        if kind < .22:
            patch.append(f"*** Delete File: {name}")
            continue
        patch.append(f"*** Update File: {name}" + dice.choice(["", " "]))
        if dice.random() < .12:
            patch.append("*** Move to: " + dice.choice(["AGENTS.md", "d.md"]))
        source, at = rules if name == "AGENTS.md" else OTHER, 0
        for _ in range(dice.randint(1, 2)):
            if dice.random() < .7:
                patch.append("@@" + (" " + dice.choice(source) if source and dice.random() < .35 else ""))
            if source and dice.random() < .9:
                start = dice.randint(min(at, len(source) - 1), len(source) - 1)
                at = min(len(source), start + dice.randint(1, 3))
                for line in source[start:at]:
                    line = line.strip() + " " if dice.random() < .15 else line
                    line = line.translate(nmr.LOOKS_LIKE) if dice.random() < .1 else line
                    patch.append(dice.choice("  -") + line)
                    if dice.random() < .3:
                        patch.append("+" + dice.choice(LINES))
                if dice.random() < .1:
                    patch.append("")
            else:
                patch.append("+" + dice.choice(LINES))
            if dice.random() < .15:
                patch.append("*** End of File")
    return "\n".join([*patch, "*** End Patch"])


def one(codex, seed):
    """None if Codex refused the patch, else (what Codex wrote, what we expected, the patch)."""
    dice = random.Random(seed)
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        rules = [dice.choice(LINES) for _ in range(dice.randint(0, 9))]
        for name, lines, end in (("AGENTS.md", rules, dice.choice(["\n", "\n", "\r\n"])), ("b.md", OTHER, "\n")):
            (folder / name).write_bytes((end.join(lines) + (end if dice.random() < .8 else "")).encode())
        patch = random_patch(dice, rules)

        def now():
            return {file.name.lower(): file.read_text(encoding="utf-8") for file in folder.iterdir()}
        expected = {**now(), **{Path(path).name.lower(): text for path, text in (nmr.patched(patch, str(folder)) or {}).items()}}
        if subprocess.run([codex, "--codex-run-as-apply-patch", patch], cwd=folder, capture_output=True).returncode:
            return None
        return now(), expected, patch


def lines_of(files, empty):
    rows = {name: [line.strip().translate(nmr.LOOKS_LIKE) for line in text.splitlines() if empty or line.strip()] for name, text in files.items()}
    return {name: lines for name, lines in rows.items() if lines}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("codex")
    parser.add_argument("--from", type=int, default=0, dest="first")
    parser.add_argument("--to", type=int, default=5000)
    args = parser.parse_args()
    with ThreadPoolExecutor(6) as pool:
        results = [result for result in pool.map(lambda seed: one(args.codex, seed), range(args.first, args.to)) if result]
    wrong = [result for result in results if lines_of(result[0], False) != lines_of(result[1], False)]
    empty = sum(lines_of(result[0], True) != lines_of(result[1], True) for result in results) - len(wrong)
    for real, expected, patch in wrong[:3]:
        print(f"{patch}\nCodex:     {real}\nnotmyrule: {expected}\n")
    print(f"{len(results)} patches that Codex accepts, {len(wrong)} read differently, {empty} more with a difference in empty lines")
    sys.exit(bool(wrong) or not results)


if __name__ == "__main__":
    main()
