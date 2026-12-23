# Quantum Safe Cryptography Scan

**Find the cryptography that quantum computers will break, before the deadlines do.**

This GitHub Action runs the [Quantum Safe Cryptography](https://quantumsafecryptography.com/?utm_source=github&utm_medium=readme) scanner in your pipeline. It finds RSA, elliptic-curve, Diffie-Hellman, weak TLS and SSH settings, legacy crypto libraries and vulnerable certificates. It ranks every finding by risk, gives a fix plan built on NIST FIPS 203, 204 and 205, and maps the findings to NIST IR 8547, NSA CNSA 2.0, the EU PQC roadmap, DORA and other mandates.

The scanner runs as a container on your runner. Your code and results stay there.

![Sample readiness report](docs/report.png)

## Try it on our sample app first

You don't need to point the scanner at your own code to see what it does. [`sample-app/`](sample-app/) is a small, deliberately vulnerable payments project (Java, Python, Node.js, Go, nginx and SSH configuration, an RSA certificate). Scan it in about two minutes.

**1. See the result without a key.** [Open the sample report](https://quantumsafecryptography.com/sample-report/qsc-report.html?utm_source=github&utm_medium=readme) in your browser. It is the real, unedited output of scanner 1.0.4 on `sample-app/`: 37 findings, 7 critical, readiness score 21. The other formats are in [`sample-report/`](sample-report/).

**2. Run it yourself.** You need Docker and a [free 30-day key](https://quantumsafecryptography.com/get-key?utm_source=github&utm_medium=readme) (name and e-mail only).

macOS or Linux:

```sh
git clone https://github.com/byterock-ai/quantum-safe-cryptography.git
cd quantum-safe-cryptography
export QSC_LICENSE_KEY=<your key>
docker run --rm -u "$(id -u):$(id -g)" -e QSC_LICENSE_KEY -v "$PWD:/src" \
  byterock/quantumsafecryptography:1 scan sample-app --format all
```

Windows (PowerShell):

```powershell
git clone https://github.com/byterock-ai/quantum-safe-cryptography.git
cd quantum-safe-cryptography
$env:QSC_LICENSE_KEY = "<your key>"
docker run --rm -e QSC_LICENSE_KEY -v "${PWD}:/src" `
  byterock/quantumsafecryptography:1 scan sample-app --format all
```

The findings print in the terminal, and the reports are written to `qsc-reports/`. Open `qsc-reports/qsc-report.html` and compare it with [`sample-report/`](sample-report/).

**3. Or run it on GitHub, with nothing to install.**

1. [Fork this repository](../../fork).
2. In your fork, add your key as a secret named `QSC_LICENSE_KEY` (**Settings → Secrets and variables → Actions**).
3. Open the **Actions** tab, enable workflows, choose **Try it on the sample app** and select **Run workflow**.

The run shows a summary with the score and top findings, puts every finding in the fork's **Security → Code scanning** tab, and keeps all reports as a downloadable artifact.

When you have seen enough, scan your own code: run the same command from your project's folder with `scan .`, or add the Action as shown below.

## Quick start

1. Get a free 30-day licence key at [quantumsafecryptography.com/get-key](https://quantumsafecryptography.com/get-key?utm_source=github&utm_medium=readme).
2. Add it to your repository as a secret named `QSC_LICENSE_KEY` (**Settings → Secrets and variables → Actions**).
3. Add `.github/workflows/quantum-safe.yml`:

```yaml
name: Quantum-safe cryptography
on: [push, pull_request]
permissions:
  contents: read
  security-events: write
jobs:
  scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: byterock-ai/quantum-safe-cryptography@v1
        with:
          license-key: ${{ secrets.QSC_LICENSE_KEY }}
          fail-on: critical
```

Each run gives you:

- **Findings in the Security tab** (GitHub code scanning, from the SARIF report), on the line of code they refer to.
- **A job summary** with the readiness score, the top findings and the mandates they map to.
- **A `quantum-safe-reports` artifact** with an HTML report for risk reviews, a CycloneDX CBOM, SARIF, JSON and a signed evidence manifest (`qsc-evidence.json`) that auditors can check.

## Inputs

| Input | Default | What it does |
|---|---|---|
| `license-key` | (required) | Your licence key, from a secret. |
| `evidence-key` | | Evidence signing key from `qsc evidence keygen`, from a secret. Without it each run signs with a new key. |
| `path` | `.` | Folder to scan, relative to the repository root. |
| `fail-on` | `none` | Fail the job on findings at or above `critical`, `high`, `medium` or `low`; `new` fails only on findings not in `baseline`. |
| `formats` | `html,sarif,cbom,json` | Report formats: `html`, `sarif`, `cbom`, `json`, `md` or `all`. SARIF and JSON are always written. |
| `output-dir` | `qsc-reports` | Where the reports go. |
| `exclude` | | Globs to skip, one per line, relative to `path`: `vendor/*`, `*.min.js`. |
| `baseline` | | An earlier `qsc-report.json`. Adds fixed / new / still-open counts. |
| `app-name` | repository name | Name shown in the reports. |
| `image` | `byterock/quantumsafecryptography:1` | Scanner image. Pin a version such as `:1.0.4` for repeatable results. |
| `upload-sarif` | `true` | Upload to code scanning. Needs `security-events: write`; private repositories need GitHub Advanced Security. |
| `upload-artifact` | `true` | Keep the reports as a workflow artifact. |

## Outputs

`exit-code` (0 passed, 1 gate tripped, 2 error, 3 licence problem), `readiness-score`, `findings`, `critical`, `high`, `report-dir`, `sarif-file`.

## Other CI systems

The scanner runs anywhere a Linux container runs. Copy-ready examples:

| CI | Example |
|---|---|
| GitHub Actions | [`examples/github-actions.yml`](examples/github-actions.yml) |
| GitHub Actions, fail pull requests only on new findings | [`examples/github-actions-pr-gate.yml`](examples/github-actions-pr-gate.yml) |
| GitLab CI | [`examples/gitlab-ci.yml`](examples/gitlab-ci.yml) |
| Jenkins | [`examples/Jenkinsfile`](examples/Jenkinsfile) |
| Azure DevOps | [`examples/azure-pipelines.yml`](examples/azure-pipelines.yml) |
| Bitbucket Pipelines | [`examples/bitbucket-pipelines.yml`](examples/bitbucket-pipelines.yml) |

The same image also scans live TLS and SSH endpoints, container images and read-only cloud inventories (AWS, Azure, GCP), and runs a local dashboard. See the [documentation](https://quantumsafecryptography.com/docs?utm_source=github&utm_medium=readme).

## Why now

- **NIST IR 8547**: quantum-vulnerable algorithms such as RSA-2048 and P-256 are deprecated after 2030 and disallowed after 2035.
- **NSA CNSA 2.0**: software and firmware signing, browsers, servers and cloud services should already support and prefer quantum-safe algorithms; signing and networking use them exclusively from 2030.
- **EU PQC roadmap and DORA**: regulated firms are expected to know where their cryptography is and to plan its replacement.
- **Harvest now, decrypt later**: data encrypted with RSA or ECDH today can be recorded now and decrypted once a large quantum computer exists.

The scanner maps findings to these mandates to help you plan and evidence the work. It does not certify compliance.

## Verify what you run

The image is signed with cosign. Check it before you use it:

```sh
cosign verify --key https://quantumsafecryptography.com/cosign.pub byterock/quantumsafecryptography:1
```

Reports are sealed in `qsc-evidence.json` (Ed25519 and ML-DSA-65). Anyone can check them, with no licence key:

```sh
docker run --rm -v "$PWD/sample-report:/r:ro" byterock/quantumsafecryptography:1 \
  verify /r --expect SHA256:tzLUg7EoqB0RBgN9/fiCCNR7Ki0Z+mUPeK4dXRAx45c
```

## Help and services

- Documentation: [quantumsafecryptography.com/docs](https://quantumsafecryptography.com/docs?utm_source=github&utm_medium=readme)
- Questions and bugs in this Action: [open an issue](../../issues)
- Readiness assessments, migration planning and team training: [contact@byterock.ai](mailto:contact@byterock.ai)

Built by [ByteRock AI](https://byterock.ai/?utm_source=github&utm_medium=readme). This repository (the Action, examples and sample app) is MIT-licensed. The scanner image is covered by its [licence terms](https://quantumsafecryptography.com/terms).
