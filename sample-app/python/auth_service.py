"""DELIBERATELY VULNERABLE SAMPLE. Do not copy into real code.

A login service that signs JWTs with RS256, keeps an Ed25519 key for webhooks,
and still hashes legacy passwords with MD5.
"""
import hashlib

import jwt
from cryptography.hazmat.primitives.asymmetric import ec, ed25519, rsa

RSA_KEY = rsa.generate_private_key(public_exponent=65537, key_size=2048)
WEBHOOK_KEY = ed25519.Ed25519PrivateKey.generate()
DEVICE_KEY = ec.generate_private_key(ec.SECP256R1())


def issue_token(user_id: str) -> str:
    return jwt.encode({"sub": user_id}, RSA_KEY, algorithm="RS256")


def sign_webhook(body: bytes) -> bytes:
    return WEBHOOK_KEY.sign(body)


def device_shared_secret(peer_public_key: ec.EllipticCurvePublicKey) -> bytes:
    return DEVICE_KEY.exchange(ec.ECDH(), peer_public_key)


def legacy_password_hash(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()
