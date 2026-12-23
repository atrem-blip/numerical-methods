def f(x):
    return x**3 - 2*x - 5

def df(x):
    return 3*x**2 - 2

# 1. Локализация: смена знака на [2, 3]
a, b = 2.0, 3.0
print(f"f({a}) = {f(a):.6f}, f({b}) = {f(b):.6f}")

# 2. Бисекция
def bisection(f, a, b, eps=1e-10, max_iter=1000):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("Нет смены знака на интервале")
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

# Ньютон с журналом
def newton(f, df, x0, eps=1e-10, max_iter=1000):
    x = x0
    log = []
    for i in range(1, max_iter+1):
        fx = f(x)
        dfx = df(x)
        if abs(dfx) < 1e-15:
            raise ValueError("Производная близка к нулю")
        x_new = x - fx / dfx
        log.append((i, x, fx, abs(x_new - x)))
        if abs(x_new - x) < eps:
            return x_new, i, log
        x = x_new
    return x, max_iter, log

# Секущие с журналом
def secant(f, x0, x1, eps=1e-10, max_iter=1000):
    log = []
    for i in range(1, max_iter+1):
        f0, f1 = f(x0), f(x1)
        if abs(f1 - f0) < 1e-15:
            raise ValueError("Знаменатель в секущих близок к нулю")
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        log.append((i, x1, f1, abs(x2 - x1)))
        if abs(x2 - x1) < eps:
            return x2, i, log
        x0, x1 = x1, x2
    return x1, max_iter, log

root_b, it_b = bisection(f, a, b)
root_n, it_n, log_n = newton(f, df, a)
root_s, it_s, log_s = secant(f, a, b)

print("\nЖурнал Ньютона (итерация, x, f(x), |Δx|):")
for row in log_n:
    print(f"  {row[0]:3d}  {row[1]:.12f}  {row[2]:.3e}  {row[3]:.3e}")

print("\nЖурнал секущих (итерация, x, f(x), |Δx|):")
for row in log_s:
    print(f"  {row[0]:3d}  {row[1]:.12f}  {row[2]:.3e}  {row[3]:.3e}")

print("\nТаблица результатов:")
print(f"{'Метод':<12} {'Корень':<22} {'Итераций':>8}")
print(f"{'Бисекция':<12} {root_b:<22.14f} {it_b:>8}")
print(f"{'Секущие':<12} {root_s:<22.14f} {it_s:>8}")
print(f"{'Ньютон':<12} {root_n:<22.14f} {it_n:>8}")

print("\nВывод:")
ratio = it_b / it_n if it_n else float('inf')
print(f"  Ньютон быстрее бисекции в {ratio:.1f} раза (по числу итераций).")
print(f"  Корни совпадают до 1e-10: бисекция vs Ньютон — {abs(root_b - root_n) < 1e-10}, "
      f"секущие vs Ньютон — {abs(root_s - root_n) < 1e-10}.")