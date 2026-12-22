import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(4)

# ---------- 1. Генерация данных ----------
x = rng.uniform(-3, 3, 50)
y = x**3 - 2*x**2 + x + 5 + rng.normal(0, 2, 50)

# ---------- 2. Полиномы степеней 1..5, R^2 и RMSE ----------
def metrics(y_true, y_pred):
    r = y_true - y_pred
    r2 = 1 - np.sum(r**2) / np.sum((y_true - y_true.mean())**2)
    rmse = np.sqrt(np.mean(r**2))
    return r2, rmse

fits, results = {}, {}
for d in range(1, 6):
    coef = np.polyfit(x, y, d)
    fits[d] = coef
    r2, rmse = metrics(y, np.polyval(coef, x))
    results[d] = (r2, rmse)
    print(f"Степень {d}: R^2 = {r2:.4f}, RMSE = {rmse:.4f}, коэф. = {np.round(coef, 4)}")

# ---------- 3. Таблица ----------
print("\nИстина: x^3 - 2x^2 + x + 5, коэф. (по убыванию степени): [1, -2, 1, 5]")
print("Степень 3:", np.round(fits[3], 3))

# ---------- 4. График: точки и все 5 полиномов ----------
xx = np.linspace(-3.2, 3.2, 300)
colors = {1:'tab:red', 2:'tab:orange', 3:'tab:green', 4:'tab:purple', 5:'tab:brown'}
plt.figure(figsize=(9.5, 6))
plt.scatter(x, y, c='k', s=35, zorder=3, label='Данные')
for d in range(1, 6):
    plt.plot(xx, np.polyval(fits[d], xx), c=colors[d], lw=1.8,
             label=f'Степень {d}')
plt.plot(xx, xx**3 - 2*xx**2 + xx + 5, 'k--', lw=2, label='Истина')
plt.xlabel('x'); plt.ylabel('y')
plt.title('Задача 2: полиномиальная аппроксимация, степени 1–5')
plt.legend(fontsize=9); plt.grid(alpha=0.3)
plt.tight_layout(); plt.savefig('task2_fits.png', dpi=150)

# ---------- 5. Графики остатков для степеней 1, 3, 5 ----------
fig, axes = plt.subplots(1, 3, figsize=(14, 4.2), sharey=True)
for ax_, d, col in [(axes[0], 1, colors[1]),
                    (axes[1], 3, colors[3]),
                    (axes[2], 5, colors[5])]:
    res = y - np.polyval(fits[d], x)
    ax_.scatter(x, res, c=col, s=30, zorder=3)
    ax_.axhline(0, c='k', lw=1.2)
    ax_.set_title(f'Остатки, степень {d}', fontsize=11)
    ax_.set_xlabel('x'); ax_.grid(alpha=0.3)
axes[0].set_ylabel('остаток')
plt.tight_layout(); plt.savefig('task2_residuals.png', dpi=150)
plt.show()

# ---------- 6. Проверка перебученности: предсказание при x = 4 ----------
for d in (3, 5):
    print(f"Предсказание при x=4 (степень {d}): {np.polyval(fits[d], 4.0):.2f}")
print("Истинное значение при x=4:", 4**3 - 2*4**2 + 4 + 5)
