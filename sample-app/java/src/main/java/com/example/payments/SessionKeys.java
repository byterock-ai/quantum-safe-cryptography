package com.example.payments;

import javax.crypto.Cipher;
import javax.crypto.KeyAgreement;
import javax.crypto.SecretKey;
import javax.crypto.spec.SecretKeySpec;
import java.security.KeyPair;
import java.security.KeyPairGenerator;
import java.security.PublicKey;

/**
 * DELIBERATELY VULNERABLE SAMPLE. Do not copy into real code.
 * Agrees session keys with classic Diffie-Hellman and wraps them with RSA, so traffic recorded today
 * can be decrypted later ("harvest now, decrypt later"). Encrypts records with AES-128 in ECB mode.
 */
public class SessionKeys {

    public byte[] agree(PublicKey peer) throws Exception {
        KeyPairGenerator dh = KeyPairGenerator.getInstance("DH");
        dh.initialize(2048);
        KeyPair mine = dh.generateKeyPair();
        KeyAgreement ka = KeyAgreement.getInstance("DH");
        ka.init(mine.getPrivate());
        ka.doPhase(peer, true);
        return ka.generateSecret();
    }

    public byte[] wrapForPartner(SecretKey key, PublicKey partnerRsaKey) throws Exception {
        Cipher rsa = Cipher.getInstance("RSA/ECB/PKCS1Padding");
        rsa.init(Cipher.WRAP_MODE, partnerRsaKey);
        return rsa.wrap(key);
    }

    public byte[] encryptRecord(byte[] key16, byte[] record) throws Exception {
        Cipher aes = Cipher.getInstance("AES/ECB/PKCS5Padding");
        aes.init(Cipher.ENCRYPT_MODE, new SecretKeySpec(key16, "AES"));
        return aes.doFinal(record);
    }
}
