"""Calculate pi using the Chudnovsky algorithm."""

from decimal import Decimal, getcontext


def calculate_pi(precision: int = 50) -> Decimal:
    getcontext().prec = precision + 2

    C = 426880 * Decimal(10005).sqrt()
    M = Decimal(1)
    L = Decimal(13591409)
    X = Decimal(1)
    K = Decimal(6)
    S = L

    for i in range(1, precision):
        M = M * (K**3 - 16 * K) / Decimal(i) ** 3
        L += 545140134
        X *= -262537412640768000
        S += M * L / X
        K += 12

    pi = C / S
    getcontext().prec = precision
    return +pi


if __name__ == "__main__":
    import sys

    digits = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    print(calculate_pi(digits))
