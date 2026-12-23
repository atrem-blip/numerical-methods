import numpy as np
import matplotlib.pyplot as plt

# --- Функция и узлы ---
f = lambda x: np.abs(x)          # <-- если функция другая, меняется только здесь
a, b, n = -2.0, 2.0, 9           # отрезок [-2, 2], 9 равномерных узлов

xn = np.linspace(a, b, n)        # -2, -1.5, ..., 2 (шаг h = 0.5)
yn = f(xn)

x_test = np.array([-1.75, -0.75, -0.25, 0.25, 0.75, 1.75])

# --- 1. Линейная интерполяция ---
def linear_interp(x, xn, yn):
    """Кусочно-линейная интерполяция между соседними узлами."""
    return np.interp(x, xn, yn)

# --- 2. Полином Лагранжа ---
def lagrange_interp(x, xn, yn):
    """Глобальный интерполяционный полином Лагранжа."""
    x = np.atleast_1d(np.asarray(x, dtype=float))
    res = np.zeros_like(x)
    for i in range(len(xn)):
        li = np.ones_like(x)
        for j in range(len(xn)):
            if j != i:
                li *= (x - xn[j]) / (xn[i] - xn[j])
        res += yn[i] * li
    return res

# --- 3. Таблица ---
y_ex  = f(x_test)                # эталон
y_lin = linear_interp(x_test, xn, yn)
y_lag = lagrange_interp(x_test, xn, yn)
e_lin = np.abs(y_lin - y_ex)
e_lag = np.abs(y_lag - y_ex)

print(f"{'x':>7} | {'f(x)':>8} | {'Линейная':>10} | {'Ош. лин.':>10} | {'Лагранж':>10} | {'Ош. Лагр.':>10}")
print("-" * 68)
for x, ye, yl, el, yg, eg in zip(x_test, y_ex, y_lin, e_lin, y_lag, e_lag):
    print(f"{x:7.2f} | {ye:8.4f} | {yl:10.4f} | {el:10.2e} | {yg:10.4f} | {eg:10.2e}")

print(f"\nСредняя ошибка: лин = {e_lin.mean():.2e}, Лагранж = {e_lag.mean():.2e}")
print(f"Макс. ошибка:   лин = {e_lin.max():.2e}, Лагранж = {e_lag.max():.2e}")

# --- 4. График ---
x_fine = np.linspace(a, b, 800)
plt.rcParams["figure.figsize"] = (10, 6)
plt.plot(x_fine, f(x_fine), "g-", lw=2, label="Истинная функция")
plt.plot(x_fine, linear_interp(x_fine, xn, yn), "b--", lw=1.5,
         label="Линейная интерполяция")
plt.plot(x_fine, lagrange_interp(x_fine, xn, yn), "r-.", lw=1.2,
         label="Полином Лагранжа (ст. 8)")
plt.plot(xn, yn, "ko", ms=7, label="Узлы таблицы")
plt.plot(x_test, y_ex, "gx", ms=9, mew=2, label="Контрольные точки")
plt.xlabel("x"); plt.ylabel("y")
plt.title("Интерполяция функции с изломом")
plt.legend(); plt.grid(alpha=0.3); plt.tight_layout()
plt.savefig("kink_interp.png", dpi=150)
plt.show()
