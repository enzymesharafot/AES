"""Member 3: AES inverse MixColumns in GF(2^8)."""
from .gf_mul import gf_mul


def inv_mix_columns(state):
    matrix = [
        [14, 11, 13, 9],
        [9, 14, 11, 13],
        [13, 9, 14, 11],
        [11, 13, 9, 14],
    ]
    result = [[0] * 4 for _ in range(4)]
    for col in range(4):
        for row in range(4):
            for k in range(4):
                result[row][col] ^= gf_mul(matrix[row][k], state[k][col])
    return result
