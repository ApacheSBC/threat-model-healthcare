"""Extract repository Mermaid blocks for independent rendering in CI."""
import re
import sys
from pathlib import Path

from validate import ROOT

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
count = 0
for path in sorted(ROOT.rglob("*.md")):
    graphs = re.findall(r"^\x60{3}mermaid\s*\n(.*?)^\x60{3}$", path.read_text(), re.M | re.S)
    for i, graph in enumerate(graphs, 1):
        name = path.relative_to(ROOT).with_suffix("").as_posix().replace("/", "_")
        (out / f"{name}-{i}.mmd").write_text(graph)
        count += 1
if count != 9:
    raise SystemExit(f"Expected nine diagrams, extracted {count}")
print(f"Extracted {count} diagrams for rendering.")
