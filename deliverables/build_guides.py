#!/usr/bin/env python3
"""Expand {{KIT:<member>:<platform>}} markers in src/*.md and build PDFs."""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KITS = HERE.parent / "kits"
SRC = HERE / "src"
BUILD = HERE / "build"
BUILD_PDF = HERE.parent / "social-coding-app" / "docs" / "build_pdf.sh"
DELIM = "KIT_EOF"
MARKER = re.compile(r"\{\{KIT:([^:{}]+):([^:{}]+)\}\}")
PLATFORMS = {
    "mac": ("~/finals-sys-int/social-coding-app", ".venv/bin/python"),
    "windows": ("~/social-coding-app", ".venv/Scripts/python"),
}


def kit_block(member: str, platform: str) -> str:
    if platform not in PLATFORMS:
        raise ValueError(f"unknown platform: {platform}")
    kit_dir = KITS / member
    if not (kit_dir / "kit.json").is_file():
        raise ValueError(f"unknown member: {member}")
    kit = json.loads((kit_dir / "kit.json").read_text())
    repo, py = PLATFORMS[platform]
    lines = [
        "```bash",
        f"cd {repo}",
        "git switch main",
        "git pull",
        f"git switch -C {kit['branch']}",
    ]
    for name in kit["files"]:
        text = (kit_dir / name).read_text().replace("\r\n", "\n").expandtabs(4)
        body = text.rstrip("\n").split("\n")
        assert DELIM not in [l.strip() for l in body], f"{name} contains a {DELIM} line"
        lines.append(f"cat > {name} <<'{DELIM}'")
        lines.extend(body)
        lines.append(DELIM)
    lines += [
        f'{py} -m unittest discover -s . -p "test_*.py" -v && \\',
        f"  git add {' '.join(kit['files'])} && \\",
        f"  (git commit -m \"{kit['commit']}\" \\",
        '   || echo "already committed") && \\',
        f"  git push -f -u origin {kit['branch']}",
        "```",
    ]
    return "\n".join(lines)


def expand(text: str) -> str:
    return MARKER.sub(lambda m: kit_block(m.group(1), m.group(2)), text)


def main() -> int:
    BUILD.mkdir(exist_ok=True)
    rc = 0
    for src in sorted(SRC.glob("*.md")):
        if src.name.startswith("_"):
            continue
        out_md = BUILD / src.name
        out_md.write_text(expand(src.read_text()))
        pdf = HERE / (src.stem + ".pdf")
        cmd = ["bash", str(BUILD_PDF), str(out_md), str(pdf)]
        css = SRC / (src.stem + ".css")
        if css.is_file():
            cmd.append(str(css))
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode:
            print(f"FAILED {src.name}: {r.stderr.strip()}")
            rc = 1
        else:
            print(f"built {pdf}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
