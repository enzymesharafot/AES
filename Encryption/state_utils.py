"""Convert AES bytes to/from column-major 4x4 state and display it."""

def to_matrix(data):

    return [
        [data[row + 4 * col] for col in range(4)]
        for row in range(4)
    ]


def display_state(state, title):

    print("\n" + title)
    print("-" * 40)

    for row in state:
        print("  ".join(f"{value:02X}" for value in row))


def from_matrix(state):

    return bytes(
        state[row][col]
        for col in range(4)
        for row in range(4)
    )
