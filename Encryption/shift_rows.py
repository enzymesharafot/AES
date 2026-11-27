def shift_rows(state):

    result = [[0] * 4 for _ in range(4)]

    for row in range(4):

        # Shift each row to the left by its row number
        result[row] = state[row][row:] + state[row][:row]

    return result
