# EXP 6 — Non-Restoring Division Algorithm

def to_binary(n, bits):
    return format(n if n >= 0 else (1 << bits) + n, f'0{bits}b')

def nonres_div(dividend, divisor, bits=4):
    A = 0
    Q = dividend
    M = divisor

    print("Non-Restoring Division\n")
    print(f"{'Step':<5}{'A':<10}{'Q':<10}{'Operation'}")
    print("-" * 45)
    print(f"{0:<5}{to_binary(A,bits+1):<10}{to_binary(Q,bits):<10}Initialize")

    for step in range(1, bits + 1):
        # Shift left (A, Q)
        A = (A << 1) | ((Q >> (bits - 1)) & 1)
        Q = (Q << 1) & ((1 << bits) - 1)

        # Subtract or add based on A's sign
        if A >= 0:
            A = A - M
            op = "Shift, Sub"
        else:
            A = A + M
            op = "Shift, Add"

        # Set Q0 based on A's sign
        if A >= 0:
            Q |= 1
            op += " → Q0=1"
        else:
            Q &= (~1)
            op += " → Q0=0"
            
        print(f"{step:<5}{to_binary(A,bits+1):<10}{to_binary(Q,bits):<10}{op}")

    if A < 0:
        A = A + M

    print("-" * 45)
    print(f"Quotient (Q)  = {Q} ({to_binary(Q,bits)})")
    print(f"Remainder (A) = {A} ({to_binary(A,bits+1)})")
    return Q, A

nonres_div(13, 3, bits=4)
