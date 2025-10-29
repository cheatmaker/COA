import struct

def ieee754(num, bits=32):
    fmt = '>f' if bits == 32 else '>d'
    bias = 127 if bits == 32 else 1023
    b = ''.join(f'{x:08b}' for x in struct.pack(fmt, num))
    s, e, m = b[0], b[1:(9 if bits==32 else 12)], b[(9 if bits==32 else 12):]
    exp = int(e, 2) - bias
    i, f = int(abs(num)), abs(num) - int(abs(num))
    fb = ''
    while f and len(fb) < (23 if bits==32 else 52):
        f *= 2; fb += str(int(f)); f -= int(f)
    print(f"Decimal: {num}\nBits: {bits}-bit")
    print(f"Sign: {s}\nExponent: {e} (biased {int(e,2)}, actual {exp})")
    print(f"Mantissa: {m}\nBinary: {bin(i)[2:]}.{fb}")
    print(f"Normalized: 1.{fb} × 2^{exp}")
    print(f"\nIEEE 754 ({bits}-bit): {s} {e} {m}")
    print("\nTable of Sign, Exponent, Mantissa:")
    print(f"{'Sign':<5}{'Exponent':<15}{'Mantissa'}")
    print(f"{s:<5}{e:<15}{m}")

# Example usage
ieee754(85.125, 32)
print("\n" + "-"*70 + "\n")
ieee754(85.125, 64)
