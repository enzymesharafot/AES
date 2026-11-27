# XOR two 4-byte words

def xor_words(word1, word2):
    """XOR corresponding bytes of two words (slides 10-11)."""
    if len(word1) != 4 or len(word2) != 4:
        raise ValueError("Each word must contain 4 bytes!")
    result = []
    for i in range(4):
        result.append(word1[i] ^ word2[i])
    return result
