import random
from fractions import Fraction
rng = random.Random(20137)
for _ in range(5000):
    M = Fraction(rng.randint(100, 5000), 1); f1 = Fraction(rng.randint(1, 15), 100); f0 = f1 + Fraction(rng.randint(1, 25), 100)
    assert M * f0 - M * f1 == M * (f0 - f1) > 0
    B = Fraction(rng.randint(1000, 10000), 1); p1 = Fraction(rng.randint(10, 60), 1); p0 = p1 + Fraction(rng.randint(10, 200), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
assert Fraction(4000, 40) - Fraction(4000, 200) == 80
print("HLTH-20137 VERIFY_ALL_PASS (5000 trials)")
