// DELIBERATELY VULNERABLE SAMPLE. Do not copy into real code.
// An API server that signs session cookies with ECDSA, encrypts customer data with RSA-OAEP
// and serves TLS with an RSA certificate that still allows TLS 1.0.
const crypto = require("crypto");
const fs = require("fs");
const https = require("https");

const { privateKey: ecKey } = crypto.generateKeyPairSync("ec", { namedCurve: "prime256v1" });
const { publicKey: rsaPub } = crypto.generateKeyPairSync("rsa", { modulusLength: 2048 });

function signCookie(value) {
  return crypto.sign("sha256", Buffer.from(value), ecKey).toString("base64url");
}

function encryptCustomerRecord(record) {
  return crypto.publicEncrypt({ key: rsaPub, oaepHash: "sha256" }, Buffer.from(JSON.stringify(record)));
}

function etag(body) {
  return crypto.createHash("sha1").update(body).digest("hex");
}

https
  .createServer(
    {
      key: fs.readFileSync(__dirname + "/../certs/server.key"),
      cert: fs.readFileSync(__dirname + "/../certs/server.crt"),
      minVersion: "TLSv1",
      ciphers: "ECDHE-RSA-AES128-SHA:DES-CBC3-SHA",
    },
    (req, res) => {
      res.setHeader("ETag", etag("hello"));
      res.end("ok");
    },
  )
  .listen(8443);

module.exports = { signCookie, encryptCustomerRecord };
