from .s_box import S_BOX


def sub_word(word):
    """Replace bytes of a word using the fixed AES S-box (slide 9)."""
    result = []
    for byte in word:
        row = byte >> 4
        col = byte & 0x0F
        result.append(S_BOX[row][col])
    return result
