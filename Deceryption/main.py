"""Member 3 main: AES-128 decryption; uses only Member 3 inverse modules."""
from .inv_shift_rows import inv_shift_rows
from .inv_sub_bytes import inv_sub_bytes
from .inv_mix_columns import inv_mix_columns
from .add_round_key import add_round_key
from shared_contract import (
    validate_state, validate_round_keys, bytes_to_state, state_to_bytes, print_state
)

def decrypo(ciphertext_state, round_keys):
    validate_state(ciphertext_state)
    validate_round_keys(round_keys)
    state = add_round_key(ciphertext_state, round_keys[10])
    for number in range(9, 0, -1):
        state = inv_shift_rows(state)
        state = inv_sub_bytes(state)
        state = add_round_key(state, round_keys[number])
        state = inv_mix_columns(state)
    state = inv_shift_rows(state)
    state = inv_sub_bytes(state)
    state = add_round_key(state, round_keys[0])
    return state

def run_member3(ciphertext_state, round_keys):
    """Compatibility entry point for the team handoff contract."""
    return decrypo(ciphertext_state, round_keys)

def main():
    # Standalone AES published known-answer example. No Member 1/2 calls required.
    from test_vectors import ROUND_KEYS, FIPS_PLAINTEXT, FIPS_CIPHERTEXT
    ciphertext_state = bytes_to_state(bytes.fromhex(FIPS_CIPHERTEXT))
    round_keys = [bytes_to_state(bytes.fromhex(key)) for key in ROUND_KEYS]
    plaintext_state = decrypo(ciphertext_state, round_keys)
    print_state("DECRYPTED STATE:", plaintext_state)
    result = state_to_bytes(plaintext_state).hex().upper()
    print("Recovered plaintext HEX:", result)
    assert result == FIPS_PLAINTEXT
    print("Member 3 standalone verification: PASS")
    print("\nHandoff: plaintext_state = run_member3(ciphertext_state, round_keys)")

if __name__ == "__main__":
    main()
