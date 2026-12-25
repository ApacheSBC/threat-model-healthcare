"""Validate traceability and arithmetic of the documentation, not the live system."""
from collections import Counter
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ID_PATTERN = re.compile(r"[STRIDE]\d+")
PRIORITIES = ("Critical", "High", "Medium", "Low")
CATEGORIES = {
    "Spoofing": "S", "Tampering": "T", "Repudiation": "R",
    "Information disclosure": "I", "Denial of service": "D", "Elevation of privilege": "E",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def table_rows(path, header):
    """Gather rows from tables with the exact requested column names."""
    rows = []
    active = False
    for line in path.read_text().splitlines():
        if not (line.startswith("|") and line.endswith("|")):
            active = False
            continue
        cols = [cell.strip() for cell in line[1:-1].split("|")]
        if cols == header:
            active = True
            continue
        if not active or all(re.fullmatch(r"[:\-]+", c) for c in cols):
            continue
        require(len(cols) == len(header), f"{path.name}: malformed row {cols[0]}")
        rows.append(cols)
    require(rows, f"{path.name}: missing table {header}")
    return rows


def by_id(rows, label):
    result = {}
    for row in rows:
        key = row[0]
        require(ID_PATTERN.fullmatch(key), f"{label}: invalid threat ID {key}")
        require(key not in result, f"{label}: duplicate ID {key}")
        result[key] = row
    return result


def priority(score):
    require(1 <= score <= 25, "score outside 1–25")
    if score >= 16:
        return "Critical"
    if score >= 10:
        return "High"
    if score >= 5:
        return "Medium"
    return "Low"


def validate(root=ROOT):
    root = root.resolve()
    t = root / "templates"
    threats = by_id(table_rows(t / "stride-threats.md", [
        "ID", "Threat", "Component", "Scenario", "Boundary", "Workshop label", "Scored priority"
    ]), "STRIDE")
    risks = by_id(table_rows(t / "risk-register.md", [
        "ID", "Threat", "Likelihood", "Impact", "Risk Score", "Priority"
    ]), "risk register")
    require(len(threats) == 31 and len(risks) == 8, "expected 31 original scenarios and eight original scored risks")
    require(risks.keys() <= threats.keys(), "scored risk not in STRIDE register")
    for key, row in threats.items():
        require(set(row[4].split("/")) <= {"TB1", "TB2", "TB3", "TB4"}, f"{key}: bad boundary")
        require(row[6] == (risks[key][5] if key in risks else "Unscored"), f"{key}: priority mismatch")

    counts = Counter()
    for key, row in risks.items():
        l, i, score = map(int, row[2:5])
        require(1 <= l <= 5 and 1 <= i <= 5, f"{key}: L/I outside 1–5")
        require(l * i == score, f"{key}: score is not L × I")
        require(row[5] == priority(score), f"{key}: incorrect priority band")
        counts[row[5]] += 1
    matrix = table_rows(t / "risk-register.md", ["Likelihood", *(f"Impact {i}" for i in range(1, 6))])
    require(len(matrix) == 5, "risk matrix must have five rows")
    require({int(row[0]) for row in matrix} == set(range(1, 6)), "risk matrix likelihood values incorrect")
    for row in matrix:
        l = int(row[0])
        for i, cell in enumerate(row[1:], 1):
            score = l * i
            require(cell == f"{score} ({priority(score)})", "risk matrix cell mismatch")

    for path in [root / "README.md", root / "reports/threat-model-report.md", t / "risk-register.md"]:
        dist = table_rows(path, ["Priority", "Count"])
        require(dist == [[p, str(counts[p])] for p in PRIORITIES], f"{path.name}: risk distribution mismatch")
    report = root / "reports/threat-model-report.md"
    report_risks = by_id(table_rows(report, ["ID", "Risk", "Score", "Priority"]), "report")
    require(report_risks.keys() == risks.keys(), "report scored risks differ")
    for key, row in report_risks.items():
        require(row[2:] == risks[key][4:], f"{key}: report score mismatch")
    categories = table_rows(report, ["STRIDE category", "Identified", "Scored", "Unscored"])
    expected = []
    for name, prefix in CATEGORIES.items():
        total = sum(k.startswith(prefix) for k in threats)
        scored = sum(k.startswith(prefix) for k in risks)
        expected.append([name, str(total), str(scored), str(total - scored)])
    expected.append(["Total", str(len(threats)), str(len(risks)), str(len(threats) - len(risks))])
    require(categories == expected, "report STRIDE counts disagree")

    controls = by_id(table_rows(t / "control-mapping.md", [
        "Risk ID", "Proposed preventive control", "Proposed detective/recovery control",
        "NIST CSF 2.0 categories", "Proposed acceptance evidence", "Status"
    ]), "controls")
    require(controls.keys() == risks.keys(), "every scored risk needs exactly one control row")
    for key, row in controls.items():
        require(all(row[1:5]) and row[5] == "Unverified", f"{key}: unsupported control status or missing evidence")
    mitre = by_id(table_rows(t / "mitre-mapping.md", [
        "STRIDE ID", "Scenario", "Candidate technique", "Rationale and limitations"
    ]), "ATT&CK")
    require(risks.keys() <= mitre.keys() <= threats.keys(), "ATT&CK coverage or ID mismatch")

    documents = sorted(root.rglob("*.md"))
    diagrams = 0
    links = 0
    for path in documents:
        data = path.read_text()
        active = None
        for line in data.splitlines():
            if line.startswith("```"):
                if active is None:
                    active = line[3:].strip()
                    if active == "mermaid":
                        diagrams += 1
                    continue
                require(line == "```", f"{path.name}: mismatched fenced block")
                active = None
        require(active is None, f"{path.name}: unclosed fenced block")
        for graph in re.findall(r"^\x60{3}mermaid\s*\n(.*?)^\x60{3}$", data, re.M | re.S):
            require(graph.lstrip().startswith(("flowchart ", "pie ")), f"{path.name}: unsupported Mermaid diagram")
        for target in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", data):
            if "://" in target or target.startswith("#"):
                continue
            destination = (path.parent / target.split("#")[0]).resolve()
            require(destination.is_relative_to(root) and destination.exists(), f"{path.name}: broken link {target}")
            links += 1
        require(not re.search(r"\[(?:Include|Link to|Current Date|Your Name)\b", data), f"{path.name}: placeholder")
    require(diagrams == 9, f"expected nine Mermaid diagrams, got {diagrams}")
    return f"PASS: {len(threats)} threat scenarios; {len(risks)} scored; {len(threats)-len(risks)} unscored; {len(controls)} control rows; {diagrams} diagram fences; {links} relative links."


if __name__ == "__main__":
    try:
        print(validate())
    except (ValueError, OSError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
