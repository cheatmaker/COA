# EXP 4 — Booth's Multiplication Algorithm

def to_binary(num, bits):
    if num < 0:
        num = (1 << bits) + num
    return format(num & ((1 << bits) - 1), f'0{bits}b')

def arithmetic_right_shift(A, Q, Q_1):
    combined = A + Q + Q_1
    shifted = combined[0] + combined[:-1]  # preserve sign bit
    return shifted[:len(A)], shifted[len(A):-1], shifted[-1]

def booths_algorithm(M, Q, bits=4):
    A = "0" * bits
    Q = to_binary(Q, bits)
    M_bin = to_binary(M, bits)
    negM_bin = to_binary(-M, bits)
    Q_1 = "0"

    print(f"Initial State:\nA = {A}, Q = {Q}, Q-1 = {Q_1}, M = {M_bin}, -M = {negM_bin}")
    print("=" * 50)

    for step in range(bits):
        print(f"\nStep {step + 1}:")
        if Q[-1] == "0" and Q_1 == "1":
            print("Condition (Q0Q-1 = 01): A = A + M")
            A = to_binary(int(A, 2) + int(M_bin, 2), bits)
        elif Q[-1] == "1" and Q_1 == "0":
            print("Condition (Q0Q-1 = 10): A = A - M")
            A = to_binary(int(A, 2) + int(negM_bin, 2), bits)
        else:
            print("Condition (Q0Q-1 = 00 or 11): No Operation")

        print(f"After operation: A = {A}, Q = {Q}, Q-1 = {Q_1}")
        A, Q, Q_1 = arithmetic_right_shift(A, Q, Q_1)
        print(f"After Arithmetic Right Shift: A = {A}, Q = {Q}, Q-1 = {Q_1}")
        print("-" * 50)

    result_bin = A + Q
    result = int(result_bin, 2)
    if result >= (1 << (2 * bits - 1)):
        result -= (1 << (2 * bits))
    print(f"\nFinal Result (Binary): {result_bin}")
    print(f"Final Result (Decimal): {result}")
    return result

# Example Run
booths_algorithm(-3, 7, bits=4)
