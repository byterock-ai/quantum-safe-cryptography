# Security

Please report security problems in this Action or in the scanner image privately to **contact@byterock.ai**, not in a public issue.

The code in `sample-app/` is deliberately vulnerable. Findings in it are expected and are not security reports.

Before you run the image, you can check its signature:

```sh
cosign verify --key https://quantumsafecryptography.com/cosign.pub byterock/quantumsafecryptography:1
```

More: [quantumsafecryptography.com/trust](https://quantumsafecryptography.com/trust)
