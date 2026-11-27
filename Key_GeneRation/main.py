import argparse
from .prepare_state import prepare_state
from .key_expansion import key_expansion
from shared_contract import validate_state, validate_round_keys, print_state

def key_schedule(plaintext, secret_key):
    """Contract: (str, str) -> (4x4 plaintext_state, 11 round_key_matrices).
    Both text inputs must be exactly 16 UTF-8 encoded bytes.
    """
    state = prepare_state(plaintext)
    key_matrix = prepare_state(secret_key)
    round_keys = key_expansion(key_matrix)
    validate_state(state)
    validate_round_keys(round_keys)
    return state, round_keys

def run_member1(plaintext, secret_key):
    """Compatibility entry point for the team handoff contract."""
    return key_schedule(plaintext, secret_key)

def main():
    parser = argparse.ArgumentParser(description="Member 1: AES-128 key expansion")
    parser.add_argument("--plaintext", default="secretmessagenow")
    parser.add_argument("--key", default="satishcjisboring")
    parser.add_argument("--show-keys", action="store_true")
    args = parser.parse_args()
    state, round_keys = key_schedule(args.plaintext, args.key)
    print_state("PLAINTEXT STATE:", state)
    print_state("\nROUND KEY 0:", round_keys[0])
    print("\nGenerated keys:", len(round_keys))
    if args.show_keys:
        for number in range(1, 11):
            print_state(f"\nROUND KEY {number}:", round_keys[number])
    print("\nHandoff: state, round_keys = run_member1(plaintext, key)")

if __name__ == "__main__":
    main()
