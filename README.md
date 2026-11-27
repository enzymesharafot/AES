# AES-128 Team Project

This educational project implements the AES-128 single-block cipher with
separate key-generation, encryption, and decryption modules, plus a team
orchestrator.

## Run from the project root

```bash
python3 team_main.py
python3 team_main.py --show-states
python3 -m Key_GeneRation.main --show-keys
python3 -m Encryption.main
python3 -m Deceryption.main
python3 -m unittest discover -v
```

The team orchestrator accepts optional plaintext and key values:

```bash
python3 team_main.py --plaintext ABCDEFGHIJKLMNOP --key abcdefghijklmnop
```

## Input and module contract

- The plaintext and key must each encode to exactly 16 UTF-8 bytes.
- The project encrypts one 16-byte block; it does not add padding or implement
  a multi-block mode.
- `Key_GeneRation.main.run_member1(plaintext, secret_key)` returns the
  plaintext state and 11 AES-128 round-key matrices.
- `Encryption.main.run_member2(state, round_keys)` returns the ciphertext
  state.
- `Deceryption.main.run_member3(ciphertext_state, round_keys)` returns the
  decrypted state.
- States and round keys are 4x4 matrices of integer byte values, packed in
  AES column-major order.

## Verification

The unittest suite checks the FIPS AES-128 known-answer vector, key expansion,
team round-trips, input validation, UTF-8 byte handling, and input immutability.

## Security scope

This is a teaching implementation of the AES-128 block primitive, not a
general-purpose secure message or file encryption system. For real data, use a
vetted authenticated-encryption library and mode such as AES-GCM with correct
nonce management.
