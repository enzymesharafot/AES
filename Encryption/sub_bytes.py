from .s_box import S_BOX


def sub_bytes(state):

    result = [[0] * 4 for _ in range(4)]

    for row in range(4):
        for col in range(4):

            result[row][col] = S_BOX[state[row][col]]

    return result
