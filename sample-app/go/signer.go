// DELIBERATELY VULNERABLE SAMPLE. Do not copy into real code.
// Firmware signing with RSA and ECDSA. CNSA 2.0 expects software and firmware signing to prefer
// quantum-safe algorithms from 2025 and use them exclusively by 2030.
package main

import (
	"crypto"
	"crypto/ecdsa"
	"crypto/elliptic"
	"crypto/rand"
	"crypto/rsa"
	"crypto/sha256"
	"fmt"
)

func signFirmwareRSA(image []byte) ([]byte, error) {
	key, err := rsa.GenerateKey(rand.Reader, 3072)
	if err != nil {
		return nil, err
	}
	digest := sha256.Sum256(image)
	return rsa.SignPKCS1v15(rand.Reader, key, crypto.SHA256, digest[:])
}

func signFirmwareECDSA(image []byte) ([]byte, error) {
	key, err := ecdsa.GenerateKey(elliptic.P384(), rand.Reader)
	if err != nil {
		return nil, err
	}
	digest := sha256.Sum256(image)
	return ecdsa.SignASN1(rand.Reader, key, digest[:])
}

func main() {
	sig, _ := signFirmwareRSA([]byte("firmware"))
	fmt.Println(len(sig))
}
