# Sample report

The real output of scanning [`../sample-app/`](../sample-app/) with scanner 1.0.4 (knowledge base 2026.12.15.1):

| File | What it is |
|---|---|
| [`qsc-report.html`](qsc-report.html) | The readiness report: score, findings, fix plan, mandates. Download it and open it in a browser. |
| [`qsc-report.md`](qsc-report.md) | The same report in Markdown, readable here on GitHub. |
| [`qsc-report.sarif`](qsc-report.sarif) | SARIF 2.1.0, for GitHub code scanning and other review tools. |
| [`qsc-cbom.cdx.json`](qsc-cbom.cdx.json) | CycloneDX cryptography bill of materials. |
| [`qsc-report.json`](qsc-report.json) | Everything, machine-readable. Use it as a `baseline` for the next scan. |
| [`qsc-evidence.json`](qsc-evidence.json) | The signed evidence manifest (Ed25519 and ML-DSA-65). |

Check that nothing has been changed since the scan (no licence key needed):

```sh
docker run --rm -v "$PWD:/r:ro" byterock/quantumsafecryptography:1 \
  verify /r --expect SHA256:tzLUg7EoqB0RBgN9/fiCCNR7Ki0Z+mUPeK4dXRAx45c
```

This README is not one of the sealed files, so editing it does not affect verification.
