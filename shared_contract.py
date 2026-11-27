"""Shared interface for all AES-128 team members. No AES round logic here."""

def validate_state(state):
    if not isinstance(state, list) or len(state) != 4:
        raise ValueError("AES state must have 4 rows")
    if any(not isinstance(row, list) or len(row) != 4 for row in state):
        raise ValueError("Each AES state row must have 4 byte values")
    if any(type(x) is not int or x < 0 or x > 255 for row in state for x in row):
        raise ValueError("AES state values must be integer bytes 0..255")

def validate_round_keys(round_keys):
    if not isinstance(round_keys, list) or len(round_keys) != 11:
        raise ValueError("AES-128 requires 11 round keys (0..10)")
    for key in round_keys:
        validate_state(key)

def bytes_to_state(block):
    if not isinstance(block, bytes) or len(block) != 16:
        raise ValueError("Block must be exactly 16 bytes")
    return [[block[row + 4 * col] for col in range(4)] for row in range(4)]

def state_to_bytes(state):
    validate_state(state)
    return bytes(state[row][col] for col in range(4) for row in range(4))

def print_state(label, state):
    validate_state(state)
    print(label)
    for row in state:
        print("  ".join(f"{x:02X}" for x in row))
