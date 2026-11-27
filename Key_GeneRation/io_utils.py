def print_matrix(matrix):
    """Print a 4x4 matrix as uppercase two-digit hex for the report."""
    for row in matrix:
        print(" ".join(f"{byte:02X}" for byte in row))


def choose_input(name, default):
    choice = input(f"Do you want to enter your own {name}? (y/n): ").strip().lower()

    if choice == "y":
        while True:
            value = input(f"Enter {name} (exactly 16 bytes): ")

            if len(value.encode("utf-8")) == 16:
                return value

            print("Invalid! Input must be exactly 16 bytes.")

    return default
