from .state_utils import to_matrix


def prepare_round_keys(round_keys):

    if len(round_keys) != 11:
        raise ValueError("AES-128 requires exactly 11 round keys.")

    keys = []

    for key in round_keys:

        if len(key) != 32:
            raise ValueError("Each round key must contain 32 hex characters.")

        key_bytes = bytes.fromhex(key)

        key_matrix = to_matrix(key_bytes)

        keys.append(key_matrix)

    return keys
