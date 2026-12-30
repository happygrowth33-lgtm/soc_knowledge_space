"""Check or refresh Mermaid blocks from their editable .mmd sources."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BLOCK = re.compile(
    r"^<!-- diagram: ([a-z0-9_]+) -->\n```mermaid\n.*?^```\n<!-- /diagram -->$",
    re.MULTILINE | re.DOTALL,
)


def sync(write=False):
    sources = {p.stem: p.read_text(encoding="utf-8").rstrip()
               for p in (ROOT / "diagrams").glob("*.mmd")}
    seen = set()
    stale = []
    if not sources:
        raise ValueError("No Mermaid sources found")

    def expand(match):
        name = match[1]
        if not sources.get(name):
            raise ValueError(f"Missing or empty diagrams/{name}.mmd")
        seen.add(name)
        return (f"<!-- diagram: {name} -->\n```mermaid\n{sources[name]}\n"
                "```\n<!-- /diagram -->")

    paths = [ROOT / "README.md"]
    for folder in ("architecture", "integrations"):
        paths.extend(sorted((ROOT / folder).rglob("*.md")))
    for path in paths:
        text = path.read_text(encoding="utf-8")
        rendered, count = BLOCK.subn(expand, text)
        if count != text.count("<!-- diagram:") or count != text.count("```mermaid"):
            raise ValueError(f"Unpaired Mermaid block in {path.relative_to(ROOT)}")
        if text != rendered:
            if write:
                path.write_text(rendered, encoding="utf-8")
            else:
                stale.append(str(path.relative_to(ROOT)))
    if sources.keys() - seen:
        raise ValueError(f"Unreferenced diagrams: {sorted(sources.keys() - seen)}")
    if stale:
        raise ValueError(f"Run python3 tools/diagrams.py --write to refresh {stale}")
    return len(seen)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Update Markdown from .mmd files")
    print(f"{sync(parser.parse_args().write)} Mermaid sources in sync")
