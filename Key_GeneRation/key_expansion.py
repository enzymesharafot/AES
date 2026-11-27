from .rot_word import rot_word
from .sub_word import sub_word
from .rcon import get_rcon
from .xor_words import xor_words


def key_expansion(key_matrix):
    """Generate 11 AES-128 round keys, each a 4x4 integer-byte matrix."""
    # Initial four words, W0-W3 (columns of the key matrix)
    words = []
    for col in range(4):
        word = [key_matrix[row][col] for row in range(4)]
        words.append(word)

    # Generate W4 to W43
    for i in range(4, 44):
        temp = words[i - 1]
        if i % 4 == 0:
            temp = rot_word(temp)
            temp = sub_word(temp)
            temp = xor_words(temp, get_rcon(i // 4))

        new_word = xor_words(words[i - 4], temp)
        words.append(new_word)

    # Group 4 successive words to form each 4x4 round key
    round_keys = []
    for r in range(11):
        four_words = words[r * 4 : r * 4 + 4]
        matrix = []
        for row in range(4):
            matrix.append([four_words[col][row] for col in range(4)])
        round_keys.append(matrix)

    return round_keys
