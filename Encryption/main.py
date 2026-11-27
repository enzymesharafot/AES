import argparse
from .encrypt_block import encrypt_block
from .state_utils import to_matrix, from_matrix
from .prepare_round_keys import prepare_round_keys
from .round_keys_data import ROUND_KEYS
from shared_contract import validate_state, validate_round_keys, print_state

def encrypt(state, round_keys):
    """Contract: (plaintext_state, round_keys) -> ciphertext_state, all 4x4."""
    validate_state(state)
    validate_round_keys(round_keys)
    plaintext_bytes = from_matrix(state)
    ciphertext_bytes = encrypt_block(plaintext_bytes, round_keys, verbose=False)
    ciphertext_state = to_matrix(ciphertext_bytes)
    validate_state(ciphertext_state)
    return ciphertext_state

def run_member2(state, round_keys):
    """Compatibility entry point for the team handoff contract."""
    return encrypt(state, round_keys)

def main():
    parser = argparse.ArgumentParser(description="Member 2: AES-128 encryption")
    parser.add_argument("--plaintext-hex", default="00112233445566778899AABBCCDDEEFF")
    args = parser.parse_args()
    block = bytes.fromhex(args.plaintext_hex)
    if len(block) != 16:
        raise ValueError("Plaintext must be exactly 16 bytes")
    state = to_matrix(block)
    demo_keys = prepare_round_keys(ROUND_KEYS)
    ciphertext = encrypt(state, demo_keys)
    print_state("ENCRYPTED STATE:", ciphertext)
    print("Ciphertext HEX:", from_matrix(ciphertext).hex().upper())
    print("\nHandoff: ciphertext_state = run_member2(state, round_keys)")
    print("NOTE: Standalone demo uses known fixed test keys; team_main uses Member 1 keys.")

if __name__ == "__main__":
    main()
