import numpy as np

# ── Аналитическая часть ──────────────────────────────────────
# f(a, b) = a - b;  ∂f/∂a = 1,  ∂f/∂b = -1
#
# cond_a = |a * ∂f/∂a / f| = |a / (a - b)|
# cond_b = |b * ∂f/∂b / f| = |b / (a - b)|
#
# При a -> b знаменатель (a - b) -> 0, значит обе cond -> ∞:
# малые возмущения a или b усиливаются во столько раз.

print("Аналитическая оценка (a = 1 + 1e-8, b = 1):")
a, b = 1 + 1e-8, 1.0
cond_a = abs(a / (a - b))
cond_b = abs(b / (a - b))
print(f"  cond_a = |a/(a-b)| = {cond_a:.6g}")
print(f"  cond_b = |b/(a-b)| = {cond_b:.6g}")

# ── Численный эксперимент ────────────────────────────────────
delta_a = 1e-9
f0 = a - b                      # значение до возмущения
f1 = (a + delta_a) - b          # после возмущения a += delta_a

delta_f = abs(f1 - f0)          # фактическое изменение
rel_actual = delta_f / f0       # фактическое ОТНОСИТЕЛЬНОЕ изменение
rel_pred = cond_a * (delta_a / a)  # предсказание: cond * относит. возмущение a

print()
print("Численный эксперимент (delta_a = 1e-9):")
print(f"  f(a, b)          = {f0:.6e}")
print(f"  f(a+da, b)       = {f1:.6e}")
print(f"  фактическое Δf/f = {rel_actual:.6g}  ({rel_actual * 100:.2f}%)")
print(f"  предсказание     = cond_a * (da/a) = {rel_pred:.6g}")
print(f"  совпадение: {np.isclose(rel_actual, rel_pred, rtol=1e-6)}")

# Бонус: собственная погрешность вычитания близких чисел
eps = np.finfo(float).eps
print()
print(f"  Погрешность машинного вычитания ~ eps * a / |a-b| "
      f"= {eps * a / abs(a - b):.2e}")

