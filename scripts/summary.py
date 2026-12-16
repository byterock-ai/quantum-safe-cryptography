"""Job summary, step outputs and a GitHub-ready SARIF copy for the Quantum Safe Cryptography Action.

Reads the scanner's qsc-report.json and qsc-report.sarif. The signed reports are never changed:
when the scan path is a subfolder, the SARIF file paths are made relative to the repository root
in a separate copy under $RUNNER_TEMP, which is the one uploaded to code scanning.
"""
import json
import os
import posixpath
import sys
from pathlib import Path

SEVERITIES = ["critical", "high", "medium", "low"]
SITE = "https://quantumsafecryptography.com"


def output(name: str, value) -> None:
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as fh:
        fh.write(f"{name}={value}\n")


def summary(text: str) -> None:
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(text)
    else:
        print(text)


def github_sarif(sarif_path: Path, scan_path: str) -> Path:
    prefix = posixpath.normpath(scan_path.replace("\\", "/")).strip("/")
    if prefix in ("", "."):
        return sarif_path
    data = json.loads(sarif_path.read_text(encoding="utf-8"))
    for run in data.get("runs", []):
        for result in run.get("results", []):
            for loc in result.get("locations", []):
                art = loc.get("physicalLocation", {}).get("artifactLocation", {})
                uri = art.get("uri")
                if uri and "://" not in uri and not uri.startswith("/"):
                    art["uri"] = f"{prefix}/{uri}"
    out = Path(os.environ.get("RUNNER_TEMP", ".")) / "qsc-report.github.sarif"
    out.write_text(json.dumps(data), encoding="utf-8")
    return out


def main() -> int:
    workspace = Path(os.environ.get("GITHUB_WORKSPACE", "."))
    reports = workspace / os.environ.get("IN_OUTPUT_DIR", "qsc-reports")
    report = reports / "qsc-report.json"
    if not report.exists():
        print(f"::warning::No report at {report}; nothing to summarise.")
        return 0
    data = json.loads(report.read_text(encoding="utf-8"))
    s = data.get("summary", {})
    sev = s.get("by_severity", {})
    score = s.get("readiness_score", "")
    risky = s.get("risky", 0)

    output("readiness-score", score)
    output("findings", risky)
    output("critical", sev.get("critical", 0))
    output("high", sev.get("high", 0))

    sarif = reports / "qsc-report.sarif"
    if sarif.exists():
        output("sarif-upload", github_sarif(sarif, os.environ.get("IN_PATH", ".")))

    prefix = posixpath.normpath(os.environ.get("IN_PATH", ".").replace("\\", "/")).strip("/")
    prefix = "" if prefix in ("", ".") else prefix + "/"
    tool = data.get("tool", {})
    lines = [
        "## Quantum Safe Cryptography scan\n",
        f"**Readiness score {score}/100** · findings to address: {risky} · "
        f"quantum-safe assets: {s.get('quantum_safe_assets', 0)}\n",
        "| Critical | High | Medium | Low |",
        "|---:|---:|---:|---:|",
        "| " + " | ".join(str(sev.get(k, 0)) for k in SEVERITIES) + " |\n",
    ]

    order = {k: i for i, k in enumerate(SEVERITIES + ["info"])}
    top = sorted((f for f in data.get("findings", []) if f.get("severity") in ("critical", "high")),
                 key=lambda f: order.get(f.get("severity"), 9))[:10]
    if top:
        lines += ["### Top findings\n", "| Severity | Where | What | Advisory |", "|---|---|---|---|"]
        for f in top:
            loc = f.get("location") or {}
            where = f"`{prefix}{loc.get('path', '')}:{loc.get('line', '')}`" if loc.get("path") else ""
            title = str(f.get("title", "")).replace("|", "\\|")
            lines.append(f"| {f.get('severity', '').upper()} | {where} | {title} | {f.get('advisory_id', '')} |")
        lines.append("")

    regs = [r for r in s.get("regulations", []) if r.get("findings")]
    if regs:
        lines += ["### Mandates these findings map to\n", "| Mandate | Findings | Next milestone |", "|---|---:|---|"]
        for r in regs:
            m = r.get("next_milestone") or {}
            nxt = f"{m.get('date', '')}: {m.get('what', '')}" if m else ""
            lines.append(f"| {r.get('short', '')} | {r.get('findings', 0)} | {nxt} |")
        lines.append("")

    lines.append(
        f"Full reports are in the **quantum-safe-reports** artifact. Scanner {tool.get('version', '')}, "
        f"knowledge base {tool.get('knowledge_version', '')}. [Docs]({SITE}/docs?utm_source=github&utm_medium=action)\n"
    )
    summary("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
