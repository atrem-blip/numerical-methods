import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(3)

# ---------- 1. Генерация данных (отдельно для двух групп) ----------
sigma1, sigma2 = 0.5, 3.0

x1 = rng.uniform(0, 10, 10)          # первая группа: 10 точек
y1 = 4*x1 - 1 + rng.normal(0, sigma1, 10)

x2 = rng.uniform(0, 10, 15)          # вторая группа: 15 точек
y2 = 4*x2 - 1 + rng.normal(0, sigma2, 15)

x = np.concatenate([x1, x2])
y = np.concatenate([y1, y2])
sigma = np.concatenate([np.full(10, sigma1), np.full(15, sigma2)])
w = 1.0 / sigma**2                   # веса wi = 1/sigma_i^2

# ---------- 2. Обычный МНК ----------
a_ols, b_ols = np.polyfit(x, y, 1)

# ---------- 3. Взвешенный МНК ----------
def weighted_lsq(x, y, w):
    Sw   = np.sum(w)
    Swx  = np.sum(w*x)
    Swy  = np.sum(w*y)
    Swx2 = np.sum(w*x**2)
    Swxy = np.sum(w*x*y)
    D = Sw*Swx2 - Swx**2
    a = (Sw*Swxy - Swx*Swy) / D
    b = (Swy*Swx2 - Swx*Swxy) / D
    return a, b

a_wls, b_wls = weighted_lsq(x, y, w)

# ---------- 4. Сравнение: R^2 и RMSE ----------
def metrics(y_true, y_pred):
    r = y_true - y_pred
    r2 = 1 - np.sum(r**2) / np.sum((y_true - y_true.mean())**2)
    rmse = np.sqrt(np.mean(r**2))
    return r2, rmse

r2_o, rmse_o = metrics(y, a_ols*x + b_ols)
r2_w, rmse_w = metrics(y, a_wls*x + b_wls)

print(f"{'Метод':<16}{'a':>9}{'b':>9}{'R^2':>9}{'RMSE':>9}")
print(f"{'Обычный МНК':<16}{a_ols:>9.4f}{b_ols:>9.4f}{r2_o:>9.4f}{rmse_o:>9.4f}")
print(f"{'Взвешенный МНК':<16}{a_wls:>9.4f}{b_wls:>9.4f}{r2_w:>9.4f}{rmse_w:>9.4f}")
print(f"{'Истина':<16}{4.0:>9.4f}{-1.0:>9.4f}")

# ---------- 5. График: точки, обе прямые, истинная прямая ----------
xx = np.linspace(0, 10, 200)
plt.figure(figsize=(9, 5.8))
plt.scatter(x1, y1, marker='o', c='tab:blue', s=55, zorder=3,
            label='Точные точки ($\\sigma_1=0.5$)')
plt.scatter(x2, y2, marker='s', c='tab:red', s=55, zorder=3,
            label='Шумные точки ($\\sigma_2=3.0$)')
plt.plot(xx, 4*xx-1, 'k--', lw=2, label='Истина: $y=4x-1$')
plt.plot(xx, a_ols*xx+b_ols, c='tab:green', lw=2,
         label=f'Обычный МНК: $a={a_ols:.2f},\\ b={b_ols:.2f}$')
plt.plot(xx, a_wls*xx+b_wls, c='tab:purple', lw=2,
         label=f'Взвешенный МНК: $a={a_wls:.2f},\\ b={b_wls:.2f}$')
plt.xlabel('x'); plt.ylabel('y')
plt.title('Задача 1: обычный и взвешенный МНК')
plt.legend(loc='lower left', fontsize=9); plt.grid(alpha=0.3)
plt.tight_layout(); plt.savefig('task1_fit.png', dpi=150)

# ---------- 6. Графики остатков ----------
res_o = y - (a_ols*x + b_ols)
res_w = y - (a_wls*x + b_wls)

fig, axes = plt.subplots(1, 2, figsize=(12, 4.8), sharey=True)
for ax_, res, title, col in [
        (axes[0], res_o, f'Остатки обычного МНК (RMSE={rmse_o:.2f})', 'tab:green'),
        (axes[1], res_w, f'Остатки взвешенного МНК (RMSE={rmse_w:.2f})', 'tab:purple')]:
    ax_.scatter(x1, res[:10], marker='o', c='tab:blue', s=55, zorder=3, label='$\\sigma_1=0.5$')
    ax_.scatter(x2, res[10:], marker='s', c='tab:red', s=55, zorder=3, label='$\\sigma_2=3.0$')
    ax_.axhline(0, c='k', lw=1.2)
    ax_.axhline(3*sigma1, c='tab:blue', ls=':', lw=1)   # ±3σ точной группы
    ax_.axhline(-3*sigma1, c='tab:blue', ls=':', lw=1)
    ax_.set_title(title, fontsize=10)
    ax_.set_xlabel('x'); ax_.grid(alpha=0.3); ax_.legend(fontsize=8)
axes[0].set_ylabel('остаток: $y_i-\\hat{y}_i$')
plt.tight_layout(); plt.savefig('task1_residuals.png', dpi=150)
plt.show()