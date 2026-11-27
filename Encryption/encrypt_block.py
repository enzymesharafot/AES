from .state_utils import to_matrix, from_matrix, display_state
from .sub_bytes import sub_bytes
from .shift_rows import shift_rows
from .mix_columns import mix_columns
from .add_round_key import add_round_key


def encrypt_block(plaintext, round_keys, verbose=True):

    # Convert plaintext into State Matrix
    state = to_matrix(plaintext)

    if verbose:
        display_state(state, "INITIAL PLAINTEXT STATE")

    # Display Initial Round Key
    if verbose:
        display_state(round_keys[0], "INITIAL ROUND KEY (K0)")

    # Initial AddRoundKey
    state = add_round_key(state, round_keys[0])

    if verbose:
        display_state(state, "INITIAL ADDROUNDKEY (ROUND 0)")

    # Rounds 1 to 9
    for round_num in range(1, 10):

        if verbose:
            print("\n" + "=" * 20)
        if verbose:
            print(f"ROUND {round_num}")
        if verbose:
            print("=" * 20)

        # SubBytes
        state = sub_bytes(state)
        if verbose:
            display_state(state, f"ROUND {round_num}: SUBBYTES")

        # ShiftRows
        state = shift_rows(state)
        if verbose:
            display_state(state, f"ROUND {round_num}: SHIFTROWS")

        # MixColumns
        state = mix_columns(state)
        if verbose:
            display_state(state, f"ROUND {round_num}: MIXCOLUMNS")

        # AddRoundKey
        state = add_round_key(state, round_keys[round_num])
        if verbose:
            display_state(state, f"ROUND {round_num}: ADDROUNDKEY")

    # Final Round (Round 10)
    if verbose:
        print("\n" + "=" * 20)
    if verbose:
        print("FINAL ROUND (ROUND 10)")
    if verbose:
        print("=" * 20)

    # SubBytes
    state = sub_bytes(state)
    if verbose:
        display_state(state, "ROUND 10: SUBBYTES")

    # ShiftRows
    state = shift_rows(state)
    if verbose:
        display_state(state, "ROUND 10: SHIFTROWS")

    # AddRoundKey (No MixColumns in final round)
    state = add_round_key(state, round_keys[10])
    if verbose:
        display_state(state, "ROUND 10: ADDROUNDKEY")

    return from_matrix(state)
