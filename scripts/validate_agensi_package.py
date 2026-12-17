"""Validate the independently distributable GuardAI package boundary.

The script intentionally packages only agensi/guardai-appsec. It prevents
upstream DIO Agent files from being added to the commercial ZIP by accident.
"""
from pathlib import Path
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "agensi" / "guardai-appsec"
REQUIRED = ("SKILL.md", "AGENTS.md", "README.md")
FORBIDDEN_PREFIXES = (
    "agent/",
    "skills/",
    "docs/",
)
FORBIDDEN_ROOT_FILES = {"AGENTS.md", "CLAUDE.md", "README.md", "app.py"}


def main() -> int:
    missing = [name for name in REQUIRED if not (PACKAGE / name).is_file()]
    if missing:
        print(f"Missing required package files: {missing}", file=sys.stderr)
        return 1

    files = sorted(
        p.relative_to(PACKAGE).as_posix()
        for p in PACKAGE.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts
    )
    if "SKILL.md" not in files:
        print("SKILL.md must be at ZIP root.", file=sys.stderr)
        return 1

    forbidden = [
        p for p in files
        if p in FORBIDDEN_ROOT_FILES or p.startswith(FORBIDDEN_PREFIXES)
    ]
    if forbidden:
        print(f"Upstream agent content detected in package: {forbidden}", file=sys.stderr)
        return 1

    target = ROOT / "dist" / "GuardAI-AppSec-Agensi.zip"
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name in files:
            archive.write(PACKAGE / name, arcname=name)

    with zipfile.ZipFile(target) as archive:
        names = archive.namelist()
        if "SKILL.md" not in names:
            print("Archive root does not contain SKILL.md.", file=sys.stderr)
            return 1
        if any(n.startswith(FORBIDDEN_PREFIXES) for n in names):
            print("Archive contains forbidden upstream content.", file=sys.stderr)
            return 1

    print(f"Package validated: {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
