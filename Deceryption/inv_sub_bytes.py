"""Member 3: invert the exact S-Box shared with Member 1."""
from .s_box import S_BOX


def generate_inverse_sbox():
    sbox = [byte for row in S_BOX for byte in row]
    inverse_sbox = [0] * 256
    for i in range(256):
        inverse_sbox[sbox[i]] = i
    return inverse_sbox


INV_SBOX = generate_inverse_sbox()


def inv_sub_bytes(state):
    return [[INV_SBOX[byte] for byte in row] for row in state]
