"""SKILL.md size ratchet + references/ integrity (F8).

SKILL.md grew 232 lines (2026-04-09) -> 2,255 lines / 222 KB (2026-07-28) at a
7.5:1 add/remove asymmetry - every byte paid on every invocation on every host.
The 2026-07-31 remediation cut it to ~1,476 lines / ~140 KB by relocating
path-conditional content to references/ (loaded on demand).

The ceilings below are CEILINGS THAT RATCHET DOWN, mirroring the coverage
floor that ratchets up (pyproject.toml fail_under). When SKILL.md shrinks,
lower the ceiling to the new size in the same PR. Never raise it to make a
diff green: new always-loaded prose must displace old prose, and new
path-conditional prose belongs in references/ behind a Read.

The BYTE ceiling is the anti-gaming guard (ISC-48): joining lines, fencing
prose into code blocks, or hiding it in comments does not reduce bytes.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "last30days"
SKILL_MD = SKILL_DIR / "SKILL.md"
REFS = SKILL_DIR / "references"

# Achieved by this PR (references/ split + LAW anchor collapse), measured on
# top of 3.21.0: 1,486 lines / 141,700 B, down from 2,294 lines / 227,977 B.
# Small slack so version bumps and one-line fixes don't flap the gate.
MAX_LINES = 1_490
MAX_BYTES = 142_000

# The only HTML comments in SKILL.md are the LAW 5/6 delimiter descriptions;
# a comment-byte budget keeps prose from hiding inside <!-- --> (ISC-48).
MAX_COMMENT_BYTES = 2_000


def test_skill_md_line_ceiling():
    lines = SKILL_MD.read_text(encoding="utf-8").count("\n")
    assert lines <= MAX_LINES, (
        f"SKILL.md is {lines} lines (ceiling {MAX_LINES}). This ceiling ratchets "
        "DOWN, never up: move path-conditional content to references/ behind a "
        "Read instead of growing the always-loaded file."
    )


def test_skill_md_byte_ceiling():
    size = len(SKILL_MD.read_bytes())
    assert size <= MAX_BYTES, (
        f"SKILL.md is {size:,} bytes (ceiling {MAX_BYTES:,}). This ceiling "
        "ratchets DOWN, never up - and it exists precisely so the line ceiling "
        "cannot be gamed by joining or fencing lines."
    )


def test_skill_md_comment_bytes_bounded():
    text = SKILL_MD.read_text(encoding="utf-8")
    comment_bytes = sum(
        len(m.encode()) for m in re.findall(r"<!--.*?-->", text, flags=re.DOTALL)
    )
    assert comment_bytes <= MAX_COMMENT_BYTES, (
        f"{comment_bytes:,} bytes inside HTML comments (budget "
        f"{MAX_COMMENT_BYTES:,}). Comments are for the LAW 5/6 delimiters, "
        "not for parking prose the size gate would otherwise count."
    )


def test_references_dir_nonempty():
    files = sorted(p.name for p in REFS.glob("*.md"))
    assert files, "references/ must hold the relocated on-demand content"


def test_every_reference_named_in_skill_md_exists():
    """Every `references/<name>.md` mention in SKILL.md resolves to a file -
    a dangling pointer means a Read will fail at runtime on every host."""
    text = SKILL_MD.read_text(encoding="utf-8")
    named = set(re.findall(r"references/([A-Za-z0-9._-]+\.md)", text))
    assert named, "SKILL.md should point at its references/ files"
    missing = [n for n in sorted(named) if not (REFS / n).is_file()]
    assert not missing, f"SKILL.md names missing reference files: {missing}"


def test_every_reference_file_is_reachable_from_skill_md():
    """No orphans: every shipped reference file is named somewhere in SKILL.md
    (directly, or via another reference file that SKILL.md names)."""
    text = SKILL_MD.read_text(encoding="utf-8")
    for ref in REFS.glob("*.md"):
        text += (ref).read_text(encoding="utf-8")  # allow one level of indirection
    named = set(re.findall(r"references/([A-Za-z0-9._-]+\.md)", text))
    orphans = [p.name for p in sorted(REFS.glob("*.md")) if p.name not in named]
    assert not orphans, (
        f"reference files never named by SKILL.md (unreachable at runtime): {orphans}"
    )
