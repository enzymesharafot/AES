"""Shared encryption / decryption operation."""


def add_round_key(state, round_key):
    return [[state[row][col] ^ round_key[row][col] for col in range(4)] for row in range(4)]
