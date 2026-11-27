from .gf_multiply import gf_multiply


def mix_columns(state):

    result = [[0] * 4 for _ in range(4)]

    for col in range(4):

        a0 = state[0][col]
        a1 = state[1][col]
        a2 = state[2][col]
        a3 = state[3][col]

        result[0][col] = (
            gf_multiply(a0, 2) ^
            gf_multiply(a1, 3) ^
            a2 ^ a3
        )

        result[1][col] = (
            a0 ^
            gf_multiply(a1, 2) ^
            gf_multiply(a2, 3) ^
            a3
        )

        result[2][col] = (
            a0 ^ a1 ^
            gf_multiply(a2, 2) ^
            gf_multiply(a3, 3)
        )

        result[3][col] = (
            gf_multiply(a0, 3) ^
            a1 ^ a2 ^
            gf_multiply(a3, 2)
        )

    return result
