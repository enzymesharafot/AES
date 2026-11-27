# Circular left rotation for one AES key word

def rot_word(word):
    """Circular left rotate a 4-byte word by one byte (slide 9)."""
    if len(word) != 4:
        raise ValueError("Word must contain 4 bytes!")
    return word[1:] + word[:1]
