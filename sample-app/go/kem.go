// The quantum-safe way: key exchange with ML-KEM-768 (NIST FIPS 203), in the Go standard library
// since Go 1.24. The scanner reports this as quantum-safe, not as a finding.
package main

import "crypto/mlkem"

func newSessionKey() (sharedKey, ciphertext []byte, err error) {
	dk, err := mlkem.GenerateKey768()
	if err != nil {
		return nil, nil, err
	}
	sharedKey, ciphertext = dk.EncapsulationKey().Encapsulate()
	return sharedKey, ciphertext, nil
}
