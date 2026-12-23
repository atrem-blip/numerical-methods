import math

print(f"{'eps':>10} {'корень x1':>18} {'корень x2':>18} {'сдвиг от 1':>12} {'отношение сдвигов':>18}")
print("-" * 80)

prev_shift = None
for eps in [1e-2, 1e-4, 1e-6]:
    # x^2 - 2x + (1 - eps) = 0
    a, b, c = 1.0, -2.0, 1.0 - eps
    D = math.sqrt(b * b - 4 * a * c)   # дискриминант = 4*eps
    x1 = (-b + D) / (2 * a)
    x2 = (-b - D) / (2 * a)
    shift = abs(x1 - 1.0)
    ratio = prev_shift / shift if prev_shift is not None else float("nan")
    print(f"{eps:>10.0e} {x1:>18.12f} {x2:>18.12f} {shift:>12.4g} {ratio:>18.4g}")
    prev_shift = shift
    