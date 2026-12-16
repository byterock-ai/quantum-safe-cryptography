package com.example.payments;

import java.nio.charset.StandardCharsets;
import java.security.KeyPair;
import java.security.KeyPairGenerator;
import java.security.MessageDigest;
import java.security.Signature;
import java.util.Base64;

/**
 * DELIBERATELY VULNERABLE SAMPLE. Do not copy into real code.
 * Signs payment tokens with RSA-2048 and ECDSA P-256, both broken by a large quantum computer
 * (Shor's algorithm), and fingerprints them with SHA-1.
 */
public class TokenSigner {

    private final KeyPair rsaKeys;
    private final KeyPair ecKeys;

    public TokenSigner() throws Exception {
        KeyPairGenerator rsa = KeyPairGenerator.getInstance("RSA");
        rsa.initialize(2048);
        this.rsaKeys = rsa.generateKeyPair();

        KeyPairGenerator ec = KeyPairGenerator.getInstance("EC");
        ec.initialize(256);
        this.ecKeys = ec.generateKeyPair();
    }

    public String signWithRsa(String token) throws Exception {
        Signature s = Signature.getInstance("SHA256withRSA");
        s.initSign(rsaKeys.getPrivate());
        s.update(token.getBytes(StandardCharsets.UTF_8));
        return Base64.getEncoder().encodeToString(s.sign());
    }

    public String signWithEcdsa(String token) throws Exception {
        Signature s = Signature.getInstance("SHA256withECDSA");
        s.initSign(ecKeys.getPrivate());
        s.update(token.getBytes(StandardCharsets.UTF_8));
        return Base64.getEncoder().encodeToString(s.sign());
    }

    public String fingerprint(String token) throws Exception {
        MessageDigest sha1 = MessageDigest.getInstance("SHA-1");
        return Base64.getEncoder().encodeToString(sha1.digest(token.getBytes(StandardCharsets.UTF_8)));
    }
}
