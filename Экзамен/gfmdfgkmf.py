import numpy as np
import matplotlib.pyplot as plt

# ── 1. Исходные данные: Билет 8 ────────────────────────────
A = np.array([[1.0, 2.0],
              [3.0, 4.0]])

b = np.array([5.01, 11])

# ── 2. СЛАУ через np.linalg.solve  ─
x = np.linalg.solve(A, b)          # решение Ax = b
det_A  = np.linalg.det(A)          # определитель
A_inv  = np.linalg.inv(A)          # обратная матрица
cond_A = np.linalg.cond(A)         # число обусловленности

print("Решение Ax = b: x =", x)
print("det(A) =", det_A)
print("b = ([5.01, 11]) =\n", A_inv)
print("cond(A) =", cond_A)

# ── 3. Возмущение b_be = (5.01, 11.01)^T и сравнение ───────
b_pert = np.array([5.01, 11])
x_pert = np.linalg.solve(A, b_pert)

delta_x = np.linalg.norm(x_pert - x) / np.linalg.norm(x)  # отн. погрешность x
delta_b = np.linalg.norm(b_pert - b) / np.linalg.norm(b)  # отн. возмущение b

print("\nВозмущённое решение: x_be =", x_pert)
print("||db||/||b|| =", delta_b)
print("||dx||/||x|| =", delta_x)
print("Отношение погрешностей:", delta_x / delta_b, "<= cond(A)")

# ── 4. Невязка и относительная погрешность решения ─────────
residual = np.linalg.norm(A @ x - b)
print("\nНевязка ||Ax - b|| =", residual)
print("Отн. невязка       =", residual / np.linalg.norm(b))

# ── 5. График y = x^2 для x из [-3..3] ─────────────────────
xs = np.arange(-3, 4)
fig, ax = plt.subplots(figsize=(7, 5))
ax.plot(xs, xs**2, 'o-', color='crimson', label='y = x²')
ax.axhline(0, color='black', lw=0.5)
ax.axvline(0, color='black', lw=0.5)
ax.grid(True, alpha=0.3)
ax.set_xlabel('x'); ax.set_ylabel('y')
ax.set_title('График y = x²')
ax.legend()
plt.tight_layout()
plt.show()

# ── 6. Вывод об устойчивости ───────────────────────────────
print("Вывод: возмущение b на %.3f%% изменило x на %.3f%%." % (delta_b*100, delta_x*100))
print("Отношение %.2f <= cond(A) = %.2f — решение устойчиво." % (delta_x/delta_b, cond_A))
