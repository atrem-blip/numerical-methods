import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["figure.figsize"] = (10, 6)

# --- Исходная таблица узлов ---
x_nodes = np.array([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
y_nodes = np.array([1.000, 1.649, 2.718, 4.482, 7.389, 12.182, 20.086])

x_test = np.array([0.25, 0.75, 1.25, 1.75, 2.25, 2.75])

# --- 1. Линейная интерполяция ---
def linear_interp(x, xn, yn):
    """Кусочно-линейная интерполяция между соседними узлами."""
    return np.interp(x, xn, yn)

# --- 2. Полином Лагранжа ---
def lagrange_interp(x, xn, yn):
    """Значение интерполяционного полинома Лагранжа в точке x."""
    x = np.asarray(x, dtype=float)
    n = len(xn)
    result = np.zeros_like(x)
    for i in range(n):
        # базисный многочлен l_i(x)
        li = np.ones_like(x)
        for j in range(n):
            if j != i:
                li *= (x - xn[j]) / (xn[i] - xn[j])
        result += yn[i] * li
    return result

# --- Эталон (точная функция e^x) ---
y_exact = np.exp(x_test)

# --- Значения обоих методов ---
y_lin = linear_interp(x_test, x_nodes, y_nodes)
y_lag = lagrange_interp(x_test, x_nodes, y_nodes)

err_lin = np.abs(y_lin - y_exact)
err_lag = np.abs(y_lag - y_exact)

# --- 3. Таблица результатов ---
print(f"{'x':>6} | {'e^x (эталон)':>13} | {'Линейная':>10} | {'Ош. лин.':>10} | "
      f"{'Лагранж':>10} | {'Ош. Лагр.':>10}")
print("-" * 72)
for x, ye, yl, el, yg, eg in zip(x_test, y_exact, y_lin, err_lin, y_lag, err_lag):
    print(f"{x:6.2f} | {ye:13.5f} | {yl:10.5f} | {el:10.2e} | {yg:10.5f} | {eg:10.2e}")

print(f"\nСредняя ошибка: линейная = {err_lin.mean():.4f}, "
      f"Лагранжа = {err_lag.mean():.2e}")
print(f"Максимальная ошибка: линейная = {err_lin.max():.4f}, "
      f"Лагранжа = {err_lag.max():.2e}")
print(f"Лагранж точнее линейной в среднем в {err_lin.mean() / err_lag.mean():.0f} раз")

# Теоретическая оценка ошибки линейной интерполяции: (h^2 / 8) * max|f''|
h = 0.5
theor_err = h**2 / 8 * np.exp(x_test)   # f''(x) = e^x
print(f"\nТеоретическая оценка (h^2/8)*max|f''| на отрезке:")
for x, el, te in zip(x_test, err_lin, theor_err):
    print(f"  x = {x:.2f}: факт = {el:.4f}, теория (граница на отрезке) ~ "
          f"{h**2/8 * np.exp(3.0):.4f}")

# --- 4. График ---
x_fine = np.linspace(0, 3, 400)
plt.plot(x_fine, np.exp(x_fine), "g-", linewidth=2, label="Истинная $e^x$")
plt.plot(x_fine, linear_interp(x_fine, x_nodes, y_nodes), "b--",
         linewidth=1.5, label="Линейная интерполяция")
plt.plot(x_fine, lagrange_interp(x_fine, x_nodes, y_nodes), "r-.",
         linewidth=1.2, label="Полином Лагранжа")
plt.plot(x_nodes, y_nodes, "ko", markersize=7, label="Узлы таблицы")
plt.plot(x_test, y_exact, "gx", markersize=8, markeredgewidth=2,
         label="Контрольные точки")

plt.xlabel("x")
plt.ylabel("y")
plt.title("Интерполяция $e^x$: линейная vs полином Лагранжа")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("interpolation.png", dpi=150)
plt.show()
