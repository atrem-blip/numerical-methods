import math

def f(x):
    return x**3 - 2*x + 2

def df(x):
    return 3*x**2 - 2

# 1. Единственность корня: смена знака только на [-2, -1]
xs = [-3 + 0.5*i for i in range(13)]
print("x : f(x) на [-3,3]:")
for x in xs:
    print(f"  {x:5.1f}  {f(x):8.3f}")
print("Смена знака только на [-2, -1] -> один действительный корень.\n")

# 2. Ньютон с x0 = 0 — журнал f'(xk) и шага
def newton_log(f, df, x0, eps=1e-10, max_iter=100):
    x = x0
    log = []
    for i in range(1, max_iter+1):
        fx = f(x)
        dfx = df(x)
        if abs(dfx) < 1e-15:
            log.append((i, x, fx, dfx, float('nan'), 'f_prime~0'))
            return x, i, log
        step = fx / dfx
        x_new = x - step
        log.append((i, x, fx, dfx, abs(step), ''))
        if abs(x_new - x) < eps:
            return x_new, i, log
        x = x_new
    return x, max_iter, log

print("Журнал Ньютона, x0 = 0 (итерация, x, f(x), f'(x), |шаг|, примечание):")
root_n0, it_n0, log_n0 = newton_log(f, df, 0.0)
for row in log_n0[:12]:
    print(f"  {row[0]:3d}  {row[1]:.10f}  {row[2]:.3e}  {row[3]:.3e}  {row[4]:.3e}  {row[5]}")
print(f"  ... итераций сделано: {it_n0}, последнее x = {root_n0:.10f}\n")

# 3. Ньютон с x0 = -2
root_n2, it_n2, _ = newton_log(f, df, -2.0)
print(f"Ньютон, x0 = -2: итераций = {it_n2}, корень = {root_n2:.14f}")

# 4. Секущие x0=-2, x1=-1
def secant_log(f, x0, x1, eps=1e-10, max_iter=100):
    log = []
    for i in range(1, max_iter+1):
        f0, f1 = f(x0), f(x1)
        if abs(f1 - f0) < 1e-15:
            log.append((i, x1, f1, float('nan'), 'denom~0'))
            return x1, i, log
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        log.append((i, x1, f1, abs(x2 - x1), ''))
        if abs(x2 - x1) < eps:
            return x2, i, log
        x0, x1 = x1, x2
    return x1, max_iter, log

root_s, it_s, _ = secant_log(f, -2.0, -1.0)
print(f"Секущие, x0=-2, x1=-1: итераций = {it_s}, корень = {root_s:.14f}")

# 5. Бисекция на [-2, -1]
def bisection(f, a, b, eps=1e-10, max_iter=1000):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("Нет смены знака")
    for i in range(1, max_iter+1):
        c = (a + b) / 2
        fc = f(c)
        if abs(fc) < eps or (b - a) / 2 < eps:
            return c, i
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
    return (a + b) / 2, max_iter

root_b, it_b = bisection(f, -2.0, -1.0)
print(f"Бисекция, [-2,-1]: итераций = {it_b}, корень = {root_b:.14f}")

# 6. Таблица
print("\nТаблица результатов:")
print(f"{'Метод':<12} {'Старт':<14} {'Корень':<22} {'Итераций':>8}")
print(f"{'Ньютон':<12} {'0':<14} {root_n0:<22.14f} {it_n0:>8}")
print(f"{'Ньютон':<12} {'-2':<14} {root_n2:<22.14f} {it_n2:>8}")
print(f"{'Секущие':<12} {'-2, -1':<14} {root_s:<22.14f} {it_s:>8}")
print(f"{'Бисекция':<12} {'[-2, -1]':<14} {root_b:<22.14f} {it_b:>8}")

print("\nВывод:")
print("  Ньютон с x0=0 не сходится: f'(0) = -2 ≠ 0, шаг = f(0)/f'(0) = 2/(-2) = -1,")
print("  поэтому x1 = 0 - (-1) = 1. Далее f'(1)=1, f(1)=1, шаг=1, x2 = 0 —")
print("  метод зацикливается между 0 и 1 (период-2, видно в журнале).")
print("  Причина — не обнуление f'(xk), а то, что шаг перебрасывает приближение")
print("  через экстремум в x=±√(2/3), где f' меняет знак, и итерация попадает в 2-цикл.")
print("  С x0=-2 старт слева от корня и от экстремума — сходимость за 5 итераций.")