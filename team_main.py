
import argparse
from Key_GeneRation.main import key_schedule
from Encryption.main import encrypt
from Deceryption.main import decrypo
from shared_contract import state_to_bytes, print_state

def run_team(plaintext, secret_key, show_states=False):
    state, round_keys = key_schedule(plaintext, secret_key)
    ciphertext_state = encrypt(state, round_keys)
    decrypted_state = decrypo(ciphertext_state, round_keys)
    if show_states:
        print_state("Key GEneRation - plaintext state:", state)
        print_state("\nEnCrypted - ciphertext state:", ciphertext_state)
        print_state("\nDeCrypted - decrypted state:", decrypted_state)
    ciphertext = state_to_bytes(ciphertext_state)
    decrypted = state_to_bytes(decrypted_state)
    if decrypted != plaintext.encode("utf-8"):
        raise AssertionError("AES-128 round-trip verification FAILED")
    return ciphertext, decrypted

def main():
    parser = argparse.ArgumentParser(description="Full AES-128 team synchronization")
    parser.add_argument("--plaintext", default="secretmessagenow")
    parser.add_argument("--key", default="satishcjisboring")
    parser.add_argument("--show-states", action="store_true")
    args = parser.parse_args()
    ciphertext, recovered = run_team(args.plaintext, args.key, args.show_states)
    print("Plaintext:     ", args.plaintext)
    print("Key:           ", args.key)
    print("Ciphertext HEX:", ciphertext.hex().upper())
    print("Decrypted:     ", recovered.decode("utf-8"))
    print("Verification:   PASS")

if __name__ == "__main__":
    main()
