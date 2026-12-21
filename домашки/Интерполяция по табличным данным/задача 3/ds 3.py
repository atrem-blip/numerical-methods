import numpy as np
import matplotlib.pyplot as plt

# --- Таблица без повреждённой точки (11 узлов) ---
hours = np.array([0, 2, 4, 6, 8, 10, 14, 16, 18, 20, 22], dtype=float)
temps = np.array([15.2, 14.1, 13.5, 14.8, 17.2, 20.5,
                  24.0, 23.2, 20.1, 17.5, 15.8])

# --- Методы интерполяции ---
def linear(x, xn, yn):
    """Кусочно-линейная интерполяция."""
    return np.interp(x, xn, yn)

def lagrange(x, xn, yn):
    """Глобальный полином Лагранжа."""
    x = np.atleast_1d(np.asarray(x, float))
    res = np.zeros_like(x)
    for i in range(len(xn)):
        li = np.ones_like(x)
        for j in range(len(xn)):
            if j != i:
                li *= (x - xn[j]) / (xn[i] - xn[j])
        res += yn[i] * li
    return res

# --- Шаг 3: восстановление при x = 12 (эталон 23.1) ---
t_true = 23.1
l12 = linear(12, hours, temps)
g12 = lagrange(12, hours, temps)[0]

print("Таблица: восстановление при x = 12 (эталон 23.1 °C)")
print(f"{'Метод':<10} | {'Значение при x=12':>18} | {'Ошибка абс.':>12} | {'Ошибка отн., %':>14}")
print("-" * 62)
print(f"{'Линейная':<10} | {l12:>18.1f} | {abs(l12-t_true):>11.2f}° | {abs(l12-t_true)/t_true*100:>13.1f}%")
print(f"{'Лагранж':<10} | {g12:>18.1f} | {abs(g12-t_true):>11.2f}° | {abs(g12-t_true)/t_true*100:>13.1f}%")

# --- Шаг 5: восстановление в отсутствующих точках 3, 7, 13, 19 ---
print("\nВосстановление в точках 3, 7, 13, 19:")
print(f"{'x':>4} | {'Линейная':>9} | {'Лагранж':>8} | {'Разница':>8}")
print("-" * 36)
for x in [3, 7, 13, 19]:
    lv = linear(x, hours, temps)
    gv = lagrange(x, hours, temps)[0]
    print(f"{x:>4} | {lv:>9.1f} | {gv:>8.1f} | {abs(lv-gv):>7.1f}°")

# --- Шаг 4: график (сетка x от 0 до 22) ---
xf = np.linspace(0, 22, 1500)
plt.rcParams["figure.figsize"] = (10, 6)
plt.plot(xf, linear(xf, hours, temps), "b--", lw=1.5, label="Линейная интерполяция")
plt.plot(xf, lagrange(xf, hours, temps), "r-.", lw=1.2, label="Полином Лагранжа")
plt.plot(hours, temps, "ko", ms=7, label="Узлы таблицы (11)")

for x in [12, 3, 7, 13, 19]:
    lv = linear(x, hours, temps)
    gv = lagrange(x, hours, temps)[0]
    if x == 12:
        plt.plot(x, t_true, "g*", ms=18, label="«Истинная» точка (12, 23.1)")
        plt.plot(x, gv, "rs", ms=9)
        plt.plot(x, lv, "bs", ms=9)
        plt.annotate("23.1", (12, t_true), textcoords="offset points",
                     xytext=(8, 6), color="g")
        plt.annotate(f"Лин: {lv:.1f}", (12, lv), textcoords="offset points",
                     xytext=(8, -16), color="b")
        plt.annotate(f"Лагр: {gv:.1f}", (12, gv), textcoords="offset points",
                     xytext=(8, 4), color="r")
    else:
        plt.plot(x, lv, "bs", ms=6)
        plt.plot(x, gv, "rs", ms=6)

plt.xlabel("Час"); plt.ylabel("t, °C")
plt.title("Восстановление температуры: линейная интерполяция vs Лагранж")
plt.xticks(range(0, 24, 2))
plt.legend(); plt.grid(alpha=0.3); plt.tight_layout()
plt.savefig("temp_interp.png", dpi=150)
plt.show()
