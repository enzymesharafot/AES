"""Member 3: right circular shift of AES rows."""


def inv_shift_rows(state):
    result = [row[:] for row in state]
    for i in range(1, 4):
        result[i] = result[i][-i:] + result[i][:-i]
    return result
