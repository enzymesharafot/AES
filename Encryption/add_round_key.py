def add_round_key(state, round_key):

    result = [[0] * 4 for _ in range(4)]

    for row in range(4):
        for col in range(4):

            result[row][col] = (
                state[row][col] ^ round_key[row][col]
            )

    return result
