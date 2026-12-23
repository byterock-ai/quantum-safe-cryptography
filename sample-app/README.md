# Sample app: deliberately vulnerable

**Do not copy any of this code or configuration into a real project.**

A small payments-style project that uses the cryptography a large quantum computer will break, so you can see what the scanner reports before you point it at your own code.

| Where | What it does wrong |
|---|---|
| `java/` | RSA-2048 and ECDSA P-256 signatures, Diffie-Hellman key agreement, RSA key wrapping, SHA-1, AES in ECB mode, an old Bouncy Castle release |
| `python/` | JWTs signed with RS256, Ed25519 and ECDH keys, MD5 password hashes, an old `cryptography` release |
| `node/` | ECDSA-signed cookies, RSA encryption, SHA-1, TLS 1.0 allowed, `node-forge` |
| `go/` | RSA and ECDSA firmware signing. `kem.go` shows the quantum-safe way: ML-KEM-768 (NIST FIPS 203) |
| `config/` | nginx with TLS 1.0/1.1 and a classical key-exchange curve; SSH with RSA/ECDSA host keys and classical key exchange |
| `certs/` | An RSA certificate. Its private key was deleted when it was made. |

Scan it yourself (needs Docker and a [free key](https://quantumsafecryptography.com/get-key?utm_source=github&utm_medium=sample-app), name and e-mail only). From the root of a clone of this repository:

```sh
export QSC_LICENSE_KEY=<your key>
docker run --rm -u "$(id -u):$(id -g)" -e QSC_LICENSE_KEY -v "$PWD:/src" \
  byterock/quantumsafecryptography:1 scan sample-app --format all
```

The reports go to `qsc-reports/`. Windows commands and a no-install way, using GitHub Actions in your own fork, are in the [main README](../README.md#try-it-on-our-sample-app-first).

Or open the result we already made: [in your browser](https://quantumsafecryptography.com/sample-report/qsc-report.html?utm_source=github&utm_medium=sample-app), or all formats in [`../sample-report/`](../sample-report/).
