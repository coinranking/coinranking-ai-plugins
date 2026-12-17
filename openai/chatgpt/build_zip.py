"""Build the ChatGPT upload zip from openai/coinranking.

The ChatGPT directory is for everyday users, so the package:
- leaves out developer skills (the Codex install keeps them),
- swaps the Claude-only connector sentence for neutral wording,
- starts each skill description with a sentence written for users,
  because ChatGPT shows skill descriptions on the public listing.

Usage: python3 openai/chatgpt/build_zip.py [output.zip]
"""
import json
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "openai" / "coinranking"
CONFIG = json.loads((Path(__file__).parent / "skills.json").read_text())


def main() -> None:
    out = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "coinranking-chatgpt.zip").resolve()
    with tempfile.TemporaryDirectory() as tmp:
        pkg = Path(tmp) / "coinranking"
        shutil.copytree(SRC, pkg, symlinks=False)
        for name in CONFIG["leave_out"]:
            shutil.rmtree(pkg / "skills" / name)

        sentence = CONFIG["connector_sentence"]
        for skill in sorted((pkg / "skills").iterdir()):
            path = skill / "SKILL.md"
            text = path.read_text()
            if sentence["from"] not in text:
                sys.exit(f"{skill.name}: connector sentence not found, update skills.json")
            text = text.replace(sentence["from"], sentence["to"])
            lead = CONFIG["description_leads"].get(skill.name)
            if not lead:
                sys.exit(f"{skill.name}: no description lead in skills.json")
            marker = "description: >-\n  "
            if marker not in text:
                sys.exit(f"{skill.name}: description block not found")
            text = text.replace(marker, f"{marker}{lead} ", 1)
            path.write_text(text)

        leftover = [p for p in pkg.rglob("*") if p.is_file() and "claude" in p.read_text(errors="ignore").lower()]
        if leftover:
            sys.exit(f"Claude-specific text left in: {leftover}")

        out.unlink(missing_ok=True)
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
            for p in sorted(pkg.rglob("*")):
                if p.is_file() and p.name != ".DS_Store":
                    zf.write(p, p.relative_to(pkg))
    print(out)


if __name__ == "__main__":
    main()
