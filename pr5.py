# EXP 5 — Restoring Division Algorithm

def to_binary(n, bits):
    return format(n if n >= 0 else (1 << bits) + n, f'0{bits}b')

def res_div(dividend, divisor, bits=4):
    A = 0
    Q = dividend
    M = divisor

    print("Restoring Division")
    print(f"{'Step':<5}{'A':<10}{'Q':<10}{'Operation'}")
    print(f"{0:<5}{to_binary(A,bits+1):<10}{to_binary(Q,bits):<10}Initialize")

    for step in range(1, bits + 1):
        A = (A << 1) | ((Q >> (bits - 1)) & 1)
        Q = (Q << 1) & ((1 << bits) - 1)

        # Subtract divisor
        A -= M

        # Check result and set Q0
        if A < 0:
            A += M
            Q &= ~1
            op = "Shift, Sub, Restore, Q0=0"
        else:
            Q |= 1
            op = "Shift, Sub, Q0=1"
        print(f"{step:<5}{to_binary(A,bits+1):<10}{to_binary(Q,bits):<10}{op}")

    print(f"Q={Q}({to_binary(Q,bits)})")
    print(f"A={A}({to_binary(A,bits+1)})")
    return A, Q

res_div(13, 3, bits=4)
