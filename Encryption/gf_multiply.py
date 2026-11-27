def gf_multiply(a, b):

    result = 0

    while b:

        if b & 1:
            result ^= a

        a <<= 1

        if a & 0x100:
            a ^= 0x11B

        b >>= 1

    return result
