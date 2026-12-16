# Quantum Safe Cryptography report — Sample payments app

**Readiness score: 21/100** · 35 findings to address · 1 quantum-safe assets · scanned 2026-12-16T14:46:34Z

| Critical | High | Medium | Low |
|---|---|---|---|
| 7 | 23 | 5 | 0 |

## Regulations and mandates

Each finding is linked to the mandates that require it to be fixed. Every row links to the primary source; the next milestone is the first one after the scan date.

| Regulation | Jurisdiction | Type | Applies to | Findings | Next milestone |
|---|---|---|---|---|---|
| [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) | United States | Guidance | US federal agencies; used as a benchmark by regulators and auditors worldwide | 32 | 2030-12-31: 112-bit quantum-vulnerable algorithms deprecated |
| [NSA CNSA 2.0](https://media.defense.gov/2022/Sep/07/2003071834/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS_.PDF) | United States | Binding | US National Security Systems, defence and their suppliers | 33 | 2027: Operating systems: support and prefer |
| [US NSM-10 / OMB M-23-02](https://www.whitehouse.gov/wp-content/uploads/2022/11/M-23-02-M-Memo-on-Migrating-to-Post-Quantum-Cryptography.pdf) | United States | Binding | US federal agencies and, through procurement, their suppliers | 30 | 2035: NSM-10 goal: mitigate as much quantum risk as feasible |
| [EU PQC roadmap](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography) | European Union | Guidance | EU Member States, operators of essential services, their suppliers | 30 | 2026-12-31: First steps: national plans, inventories, awareness |
| [EU DORA](https://eur-lex.europa.eu/eli/reg_del/2024/1774/oj) | European Union | Binding | EU banks, insurers, investment firms, payment institutions, and their critical ICT providers | 35 | In force |
| [UK NCSC PQC timelines](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) | United Kingdom | Guidance | UK organisations, critical national infrastructure and government | 30 | 2028: Discovery complete; initial migration plan |
| [Australia ASD ISM](https://www.cyber.gov.au/business-government/secure-design/planning-for-post-quantum-cryptography) | Australia | Supervisory | Australian government and critical infrastructure; widely used as a benchmark | 30 | 2030-12-31: Cease use of traditional asymmetric cryptography |
| [Canada CCCS roadmap](https://www.cyber.gc.ca/en/guidance/roadmap-migration-post-quantum-cryptography-government-canada-itsm40001) | Canada | Guidance | Government of Canada; guidance for Canadian organisations | 30 | 2031-12-31: High-priority systems migrated |
| [India DST quantum-safe roadmap](https://dst.gov.in/sites/default/files/Report_TaskForce_PQMigration_4Feb26%20%28v1%29.pdf) | India | Guidance | Critical information infrastructure and enterprises in India; vendors supplying them | 30 | 2027: Critical sectors: crypto inventory, risk assessment, pilots |
| [CERT-In CBOM guidelines](https://www.cert-in.org.in/) | India | Guidance | Government, public sector, essential services and software suppliers in India | 35 | In force |
| [RBI Q-SAFE](https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64154) | India | Supervisory | Banks, NBFCs, payment system operators regulated by RBI | 30 | 2026-12-22: Public comments on the committee report close |
| [SAMA quantum circular](https://rulebook.sama.gov.sa/) | Saudi Arabia | Binding | SAMA-licensed banks, finance companies and payment service providers | 30 | 2026-12-31: Cryptographic asset inventory and classification |
| [MAS quantum advisory](https://www.mas.gov.sg/regulation/circulars) | Singapore | Supervisory | MAS-regulated financial institutions | 30 | In force |
| [G7 Cyber Expert Group](https://home.treasury.gov/system/files/136/G7-CEG-Quantum-Roadmap.pdf) | G7 | Guidance | Financial sector in G7 jurisdictions | 30 | In force |

## Findings

| Severity | Readiness | Advisory | Location | Finding |
|---|---|---|---|---|
| critical | Fix available | QSC-PROTO-0101 | `config/nginx.conf:11` | nginx ssl_ecdh_curve without hybrid post-quantum group (prime256v1) |
| critical | Fix available | QSC-PROTO-0103 | `config/sshd_config:4` | SSH KexAlgorithms without post-quantum hybrid (diffie-hellman-group14-sha256,ecdh-sha2-nistp256) |
| critical | Fix available | QSC-ALG-0003 | `java/src/main/java/com/example/payments/SessionKeys.java:19` | Key pair generation (DH) |
| critical | Fix available | QSC-ALG-0003 | `java/src/main/java/com/example/payments/SessionKeys.java:22` | Key agreement (DH) |
| critical | Fix available | QSC-ALG-0001 | `java/src/main/java/com/example/payments/SessionKeys.java:29` | Asymmetric encryption (RSA) |
| critical | Fix available | QSC-ALG-0001 | `node/server.js:16` | RSA encryption (publicEncrypt) |
| critical | Fix available | QSC-ALG-0003 | `python/auth_service.py:25` | ECDH key exchange |
| high | Waiting for standard | QSC-PROTO-0105 | `certs/server.crt:1` | Certificate key RSA 2048-bit, signed with sha256WithRSAEncryption, expires 2036-12-13 — O=Example Payments (sample),CN=payments.example.com |
| high | Fix available | QSC-PROTO-0102 | `config/nginx.conf:9` | nginx ssl_protocols allows TLSv1 |
| high | Fix available | QSC-ALG-0002 | `config/sshd_config:2` | SSH host key type rsa |
| high | Fix available | QSC-ALG-0004 | `config/sshd_config:3` | SSH host key type ecdsa |
| high | Fix available | QSC-ALG-0001 | `go/signer.go:17` | RSA key generation 3072 |
| high | Fix available | QSC-ALG-0002 | `go/signer.go:22` | RSA signature (SignPKCS1v15) |
| high | Fix available | QSC-ALG-0004 | `go/signer.go:26` | ECDSA (GenerateKey) |
| high | Fix available | QSC-ALG-0004 | `go/signer.go:31` | ECDSA (SignASN1) |
| high | Upgrade required | QSC-LIB-0205 | `java/pom.xml:12` | org.bouncycastle:bcprov-jdk15on@1.70 — crypto provider (legacy artefact) without post-quantum algorithms |
| high | Fix available | QSC-ALG-0001 | `java/src/main/java/com/example/payments/TokenSigner.java:21` | Key pair generation (RSA) |
| high | Fix available | QSC-ALG-0004 | `java/src/main/java/com/example/payments/TokenSigner.java:25` | Key pair generation (EC) |
| high | Fix available | QSC-ALG-0002 | `java/src/main/java/com/example/payments/TokenSigner.java:31` | Digital signature (SHA256withRSA) |
| high | Fix available | QSC-ALG-0004 | `java/src/main/java/com/example/payments/TokenSigner.java:38` | Digital signature (SHA256withECDSA) |
| high | Fix available | QSC-ALG-0006 | `java/src/main/java/com/example/payments/TokenSigner.java:45` | Weak hash function (SHA-1) |
| high | Fix available | QSC-ALG-0001 | `node/package.json:9` | node-forge@1.3.0 — crypto / PKI in JS without post-quantum algorithms |
| high | Fix available | QSC-ALG-0004 | `node/server.js:8` | Key pair generation (ec) |
| high | Fix available | QSC-ALG-0001 | `node/server.js:9` | Key pair generation (rsa) |
| high | Fix available | QSC-ALG-0006 | `node/server.js:20` | Weak hash (sha1) |
| high | Fix available | QSC-PROTO-0102 | `node/server.js:28` | Legacy TLS minimum version (TLSv1) |
| high | Fix available | QSC-ALG-0001 | `python/auth_service.py:11` | RSA key generation 2048 |
| high | Fix available | QSC-ALG-0004 | `python/auth_service.py:12` | Ed25519 signature key |
| high | Fix available | QSC-ALG-0004 | `python/auth_service.py:13` | Elliptic-curve key generation (SECP256R1) |
| high | Fix available | QSC-ALG-0006 | `python/auth_service.py:29` | Weak hash (md5) |
| medium | Upgrade required | QSC-LIB-0202 | `java/pom.xml` | Java 17 — native post-quantum algorithms need Java 24+ |
| medium | Waiting for provider | QSC-PROTO-0104 | `node/package.json:8` | jsonwebtoken@8.5.1 — JWT with quantum-vulnerable algorithms; the post-quantum standard exists but this library lacks it |
| medium | Waiting for provider | QSC-PROTO-0104 | `python/auth_service.py:17` | JWT signed with RS256 |
| medium | Upgrade required | QSC-LIB-0207 | `python/requirements.txt:1` | cryptography@41.0.0 — post-quantum support needs 50.0+ (crypto library) |
| medium | Waiting for provider | QSC-PROTO-0104 | `python/requirements.txt:2` | PyJWT@2.8.0 — JWT with quantum-vulnerable algorithms; the post-quantum standard exists but this library lacks it |

## Advisories referenced

- **QSC-ALG-0004 — Elliptic-curve signatures (ECDSA, EdDSA, secp256k1)** (Fix available): Move to ML-DSA-65 (FIPS 204); see QSC-ALG-0002 for code. Use SLH-DSA where very long-term trust is needed. Required by: NIST IR 8547, NSA CNSA 2.0, US NSM-10 / OMB M-23-02, EU PQC roadmap, EU DORA, UK NCSC PQC timelines, Australia ASD ISM, Canada CCCS roadmap, India DST quantum-safe roadmap, RBI Q-SAFE, CERT-In CBOM guidelines, SAMA quantum circular, MAS quantum advisory, G7 Cyber Expert Group.
- **QSC-ALG-0001 — RSA used for encryption or key transport (harvest-now-decrypt-later exposure)** (Fix available): Replace RSA key transport with ML-KEM-768 (FIPS 203), or with hybrid X25519MLKEM768 inside TLS 1.3, and protect bulk data with AES-256. Required by: NIST IR 8547, NSA CNSA 2.0, US NSM-10 / OMB M-23-02, EU PQC roadmap, EU DORA, UK NCSC PQC timelines, Australia ASD ISM, Canada CCCS roadmap, India DST quantum-safe roadmap, RBI Q-SAFE, CERT-In CBOM guidelines, SAMA quantum circular, MAS quantum advisory, G7 Cyber Expert Group.
- **QSC-ALG-0003 — Classical key agreement (ECDH, X25519, finite-field Diffie-Hellman)** (Fix available): Use hybrid key exchange: X25519MLKEM768 in TLS 1.3, mlkem768x25519-sha256 in SSH, or ML-KEM-768 combined with the existing ECDH in custom protocols. Required by: NIST IR 8547, NSA CNSA 2.0, US NSM-10 / OMB M-23-02, EU PQC roadmap, EU DORA, UK NCSC PQC timelines, Australia ASD ISM, Canada CCCS roadmap, India DST quantum-safe roadmap, RBI Q-SAFE, CERT-In CBOM guidelines, SAMA quantum circular, MAS quantum advisory, G7 Cyber Expert Group.
- **QSC-ALG-0002 — RSA digital signatures** (Fix available): Move to ML-DSA-65 (FIPS 204); use SLH-DSA (FIPS 205) or LMS/XMSS for long-lived roots and firmware signing. Required by: NIST IR 8547, NSA CNSA 2.0, US NSM-10 / OMB M-23-02, EU PQC roadmap, EU DORA, UK NCSC PQC timelines, Australia ASD ISM, Canada CCCS roadmap, India DST quantum-safe roadmap, RBI Q-SAFE, CERT-In CBOM guidelines, SAMA quantum circular, MAS quantum advisory, G7 Cyber Expert Group.
- **QSC-ALG-0006 — Broken hash functions (MD5, SHA-1)** (Fix available): Use SHA-384 or SHA3-384 (CNSA 2.0); SHA-256 is acceptable outside CNSA 2.0 scope. Required by: NSA CNSA 2.0, EU DORA, CERT-In CBOM guidelines.
- **QSC-PROTO-0104 — JWT / JOSE tokens signed with RSA or ECDSA (RS256, PS256, ES256, EdDSA)** (Waiting for provider): Waiting for libraries and identity providers to adopt RFC 9964: build crypto-agility now so the algorithm can be switched by configuration. Required by: NIST IR 8547, NSA CNSA 2.0, US NSM-10 / OMB M-23-02, EU PQC roadmap, EU DORA, UK NCSC PQC timelines, Australia ASD ISM, Canada CCCS roadmap, India DST quantum-safe roadmap, RBI Q-SAFE, CERT-In CBOM guidelines, SAMA quantum circular, MAS quantum advisory, G7 Cyber Expert Group.
- **QSC-PROTO-0102 — Legacy TLS/SSL protocol versions enabled (SSLv3, TLS 1.0, TLS 1.1)** (Fix available): Allow TLS 1.3 (and TLS 1.2 only where required). Required by: NIST IR 8547, EU DORA, CERT-In CBOM guidelines.
- **QSC-PROTO-0101 — TLS without hybrid post-quantum key exchange** (Fix available): Enable TLS 1.3 with X25519MLKEM768 listed first; keep X25519 as a fallback for old clients. Required by: NIST IR 8547, NSA CNSA 2.0, US NSM-10 / OMB M-23-02, EU PQC roadmap, EU DORA, UK NCSC PQC timelines, Australia ASD ISM, Canada CCCS roadmap, India DST quantum-safe roadmap, RBI Q-SAFE, CERT-In CBOM guidelines, SAMA quantum circular, MAS quantum advisory, G7 Cyber Expert Group.
- **QSC-PROTO-0103 — SSH without post-quantum hybrid key exchange** (Fix available): Enable mlkem768x25519-sha256 (OpenSSH 9.9+, default in 10.0) or sntrup761x25519-sha512 first in KexAlgorithms. Required by: NIST IR 8547, NSA CNSA 2.0, US NSM-10 / OMB M-23-02, EU PQC roadmap, EU DORA, UK NCSC PQC timelines, Australia ASD ISM, Canada CCCS roadmap, India DST quantum-safe roadmap, RBI Q-SAFE, CERT-In CBOM guidelines, SAMA quantum circular, MAS quantum advisory, G7 Cyber Expert Group.
- **QSC-PROTO-0105 — X.509 certificate or key with a quantum-vulnerable algorithm** (Waiting for standard): Private PKI: plan ML-DSA roots and intermediates now. Public certificates: automate issuance (ACME) and track CA/browser roadmaps. Required by: NIST IR 8547, NSA CNSA 2.0, US NSM-10 / OMB M-23-02, EU PQC roadmap, EU DORA, UK NCSC PQC timelines, Australia ASD ISM, Canada CCCS roadmap, India DST quantum-safe roadmap, RBI Q-SAFE, CERT-In CBOM guidelines, SAMA quantum circular, MAS quantum advisory, G7 Cyber Expert Group.
- **QSC-LIB-0205 — Bouncy Castle version without final FIPS 203/204/205 algorithms** (Upgrade required): Upgrade to bcprov-jdk18on 1.79+ (Java) or BouncyCastle.Cryptography 2.5+ (.NET). Required by: NIST IR 8547, NSA CNSA 2.0, US NSM-10 / OMB M-23-02, EU PQC roadmap, EU DORA, UK NCSC PQC timelines, Australia ASD ISM, Canada CCCS roadmap, India DST quantum-safe roadmap, RBI Q-SAFE, CERT-In CBOM guidelines, SAMA quantum circular, MAS quantum advisory, G7 Cyber Expert Group.
- **QSC-LIB-0202 — Java runtime older than JDK 24 (no ML-KEM / ML-DSA)** (Upgrade required): Plan the move to the next LTS with PQC (JDK 25 LTS), or add Bouncy Castle 1.79+ as a provider meanwhile. Required by: NIST IR 8547, NSA CNSA 2.0, US NSM-10 / OMB M-23-02, EU PQC roadmap, EU DORA, UK NCSC PQC timelines, Australia ASD ISM, Canada CCCS roadmap, India DST quantum-safe roadmap, RBI Q-SAFE, CERT-In CBOM guidelines, SAMA quantum circular, MAS quantum advisory, G7 Cyber Expert Group.
- **QSC-LIB-0207 — Python crypto library without post-quantum algorithms** (Fix available): Standardise on pyca/cryptography 50+ (ML-KEM-768/1024, ML-DSA-44/65/87) for app-level crypto, and on OpenSSL 3.5+ for hybrid TLS. Required by: NIST IR 8547, NSA CNSA 2.0, US NSM-10 / OMB M-23-02, EU PQC roadmap, EU DORA, UK NCSC PQC timelines, Australia ASD ISM, Canada CCCS roadmap, India DST quantum-safe roadmap, RBI Q-SAFE, CERT-In CBOM guidelines, SAMA quantum circular, MAS quantum advisory, G7 Cyber Expert Group.

---

Generated by [Quantum Safe Cryptography](https://quantumsafecryptography.com) 1.0.4 by [byterock.ai](https://byterock.ai). Help with your post-quantum migration: contact@byterock.ai
