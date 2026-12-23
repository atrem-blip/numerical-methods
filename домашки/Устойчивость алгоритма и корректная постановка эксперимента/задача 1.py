import numpy as np


def cond_number(f, df, x):
    """Число обусловленности cond = |x * f'(x) / f(x)|."""
    return abs(x * df(x) / f(x))


def classify(c):
    """Хорошо, если cond мало; плохо, если велико (порог условно ~10)."""
    return "хорошо обусловлена" if c < 10 else "плохо обусловлена"


# ── Список задач: (название, f, f', x) ───────────────────────
tasks = [
    ("1) f(x) = sqrt(x)", lambda t: np.sqrt(t), lambda t: 1 / (2 * np.sqrt(t)), 1e-8),
    ("2) f(x) = ln(x)",   lambda t: np.log(t),  lambda t: 1 / t,               1.001),
    ("3) f(x) = x - 1",   lambda t: t - 1,      lambda t: 1.0,                1 + 1e-6),
    ("4) f(x) = sin(x)",  lambda t: np.sin(t),  lambda t: np.cos(t),          np.pi / 2),
]

# ── Расчёт ───────────────────────────────────────────────────
results = []
for name, f, df, x in tasks:
    c = cond_number(f, df, x)
    results.append((name, x, f(x), c, classify(c)))

print(f"{'Задача':22s} {'x':>12s} {'f(x)':>12s} {'cond':>12s}  вывод")
print("-" * 78)
for name, x, fx, c, verdict in results:
    print(f"{name:22s} {x:>12.6g} {fx:>12.6g} {c:>12.4g}  {verdict}")

# ── Вывод ────────────────────────────────────────────────────
print()
print("По возрастанию обусловленности:")
for name, x, fx, c, verdict in sorted(results, key=lambda r: r[3]):
    print(f"  {name:22s} cond ~ {c:.4g}")

worst = max(results, key=lambda r: r[3])
print()
print(f"Самая опасная: {worst[0]} — cond ~ {worst[3]:.4g}.")
print("При f(x0) ~ 0 относительная ошибка умножается на cond: если вычислить")
print("x с погрешностью 1e-16, значение f исказится в ~1e6 раз сильнее.")
