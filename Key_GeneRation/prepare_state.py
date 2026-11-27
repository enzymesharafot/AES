# Convert a 16-byte text value into an AES state matrix

def prepare_state(text):
    """Convert exactly 16 UTF-8 bytes to a column-major 4x4 AES matrix."""
    data = text.encode("utf-8")
    if len(data) != 16:
        raise ValueError("Input must be exactly 16 bytes!")

    state = [[0] * 4 for _ in range(4)]
    for i in range(16):
        row = i % 4
        col = i // 4
        state[row][col] = data[i]
    return state
