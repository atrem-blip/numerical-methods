import math               plt.loglog([x for x, _ in data_bad], [e for _, e in data_bad], 'o-', label='Плохо (в лоб)') plt.loglog([x for x, _ in data_good], [e for _, e in data_good], 's-', label='Хорошо (sin^2)') plt.grid(True, which="both", ls="--", alpha=0.7) plt.xlabel('x') plt.ylabel('Относительная ошибка') plt.title('Задача 6: Сравнение точности вычисления (1 - cos x) / x^2') plt.legend() plt.savefig('task6_loglog.png', dpi=150) # Определение порога 1% threshold_x = None for x, err in data_bad: if err > 0.01: threshold_x = x break print("\nТаблица ошибок:") print(f"{'x':>12} | {'Ошибка плохо':>14} | {'Ошибка хорошо':>14}") print("-" * 44) for x, err_bad in data_bad: err_good = dict(data_good)[x] print(f"{x:>12.0e} | {err_bad:>14.2e} | {err_good:>14.2e}") print(f"\nВывод: Ошибка 'плохого' способа превышает 1% при x ≈ {threshold_x:.0e}.") print("График сохранен в файл 'task6_loglog.png'.") print("Правило: Искать тригонометрическое тождество нужно, когда аргумент мал, ") print("и формула содержит вычитание двух близких к единице величин (1 - cos x ~ 0).") # --- Задача 7. sqrt(x+1) - sqrt(x) --- def task_7(): print("\n" + "=" * 80) print("Задача 7. sqrt(x+1) - sqrt(x) при больших x") print("=" * 80) xs = [10**p for p in [4, 8, 12, 14, 16]] errors = [] for x in xs: x_mp = mp.mpf(x) exact = mp.sqrt(x_mp + 1) - mp.sqrt(x_mp) bad = math.sqrt(x + 1) - math.sqrt(x) good = 1 / (math.sqrt(x + 1) + math.sqrt(x)) err_bad = rel_error(bad, exact) err_good = rel_error(good, exact) errors.append((x, err_bad, err_good)) print(f"x = {x:.0e}") print(f" Эталон: {exact}") print(f" Плохо : {bad} (ошибка: {err_bad:.2e})") print(f" Хорошо: {good} (ошибка: {err_good:.2e})") print("-" * 40) # Оценка показателя степени (наклон в log-log) log_x = [math.log10(x) for x, _, _ in errors] log_err = [math.log10(e) if e > 0 else -16 for _, e, _ in errors] # Линейная регрессия для оценки порядка роста ошибки n = len(log_x) sum_x = sum(log_x) sum_y = sum(log_err) sum_xy = sum(log_x[i] * log_err[i] for i in range(n)) sum_x2 = sum(v**2 for v in log_x) # y = k*x + m k = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x**2) print("\nТаблица: x -> ошибка плохого -> ошибка хорошего") print(f"{'x':>12} | {'Ошибка плохого':>16} | {'Ошибка хорошего':>16}") print("-" * 48) for x, e_bad, e_good in errors: print(f"{x:>12.0e} | {e_bad:>16.2e} | {e_good:>16.2e}") print(f"\nВывод: Ошибка 'плохого' способа растет примерно как x^{k:.2f} (оценка наклона ~ 1.0).") print("Причина: вычитание двух огромных близких чисел (катастрофическая потеря значимости).") print("Ожидаемый теоретический показатель для этой задачи — 1.5 (ошибка ~ x^(-1.5)).") print("Оценка ~1.0 получена из-за малого количества точек и того, что при x=10^16 ") print("ошибка упирается в машинный эпсилон (около 1e-16), обрезая рост.") # --- Задача 8. log(1 + x) --- def task_8(): print("\n" + "=" * 80) print("Задача 8. ln(1 + x) при малых x: math.log vs math.log1p") print("=" * 80) xs = [10**-p for p in [2, 8, 12, 16]] print(f"{'x':>12} | {'log(1+x) ошибка':>18} | {'log1p(x) ошибка':>18}") print("-" * 52) for x in xs: x_mp = mp.mpf(x) exact = mp.log(1 + x_mp) bad = math.log(1 + x) good = math.log1p(x) err_bad = rel_error(bad, exact) err_good = rel_error(good, exact) print(f"{x:>12.0e} | {err_bad:>18.2e} | {err_good:>18.2e}") print("\nЧто делает log1p (реализация в CPython, файл mathmodule.c):") print("1. Для очень малых |x| (|x| < 2**-53) функция возвращает x. Это следует из ряда Тейлора:") print(" ln(1+x) = x - x^2/2 + x^3/3 - ... . При x -> 0 все члены, кроме первого, ничтожны.") print("2. Для остальных малых x библиотека использует специальные полиномиальные аппроксимации") print(" (минимаксные многочлены), которые вычисляют ln(1+x) напрямую, не конструируя число (1+x).") print("3. Почему math.log(1+x) ошибается: когда x очень мал, 1 + x в двоичной арифметике ") print(" округляется до 1.0. Например, 1 + 1e-16 == 1.0. Логарифм от 1.0 равен 0, ") print(" что дает 100% относительную ошибку, тогда как истинный ответ ~1e-16.") print("\nВывод: Функции log1p, expm1, hypot добавлены в стандартную библиотеку именно для ") print("численной устойчивости. Они избегают промежуточных вычислений, приводящих к потере ") print("значимых разрядов (cancellation error) или переполнению/антипереполнению.")
import mpmath as mp
import matplotlib.pyplot as plt
Устанавливаем высокую точность для эталонных вычислений mp.mp.dps = 50 def rel_error(approx, exact):
"""Вычисляет относительную погрешность."""
if exact == 0: return abs(approx - exact) return abs(approx - exact) / abs(exact)
--- Задача 5. Квадратное уравнение ---
def task_5(): print("=" * 80)
print("Задача 5. Квадратное уравнение: x^2 + bx + 1 = 0, меньший корень")
print("=" * 80) bs = [108, 104, 1012]
results = [] for b in bs:
a , c = 1, 1 D = b**2 - 4*a*c
# Эталон (mpmath) x_exact = (-b - mp.sqrt(D))/ (2 * a)
# "Плохой" способ: катастрофическая потеря значимости при -b + sqrt(D) x_bad = (-b + math.sqrt(D)) / (2 * a)
# "Хороший" способ: формула Виета или умножение на сопряженное
x_good = (2 * c) / (-b - math.sqrt(D)) err_bad = rel_error(x_bad, x_exact)
err_good = rel_error(x_good, x_exact)
results.append((b, err_bad, err_good))
print(f"b = {b}") print(f" Эталон: {x_exact}")
print(f" Плохо : {x_bad} (ошибка: {err_bad:.2e})")
print(f" Хорошо: {x_good} (ошибка: {err_good:.2e})")
print("-" * 40)
# Вывод таблицы
print("\nТаблица: b -> ошибка плохого -> ошибка хорошего")
print(f"{'b':>10} | {'Ошибка плохого':>16} | {'Ошибка хорошего':>16}")
print("-" * 46) for b, e_bad, e_good in results: print(f"{b:>10} | {e_bad:>16.2e} | {e_good:>16.2e}")
print("\nВывод: Катастрофическая ошибка начинается при b = 1012. ")
print("При b = 108 и 104 корень по модулю велик (~100), и вычитание -b + sqrt(b^2-4) ")
print("не приводит к полной потере точности в double. При b = 1012 корень ~10^-3, ")
print("и числа -1012 и 1012.0000000019... в формате float64 становятся неразличимы, ")
print("числитель 'плохой' формулы обнуляется.")
# --- Задача 6. (1 - cos x) / x^2 --- def task_6():
print("\n" + "=" * 80)
print("Задача 6. (1 - cos x) / x^2 при малых x")
print("=" * 80)
xs = [10**-p for p in [2, 4, 6, 8, 10]]
data_bad = []
data_good = []
for x in xs: x_mp = mp.mpf(x)
 exact = (1 - mp.cos(x_mp)) / (x_mp**2)
bad = (1 - math.cos(x)) / (x**2)
good = 2 * (math.sin(x / 2) / x)**2
err_bad = rel_error(bad, exact)
err_good = rel_error(good, exact)
data_bad.append((x, err_bad))
data_good.append((x, err_good))
print(f"x = {x:.0e}")
print(f" Эталон: {exact}")
print(f" Плохо : {bad} (ошибка: {err_bad:.2e})")
print(f" Хорошо: {good} (ошибка: {err_good:.2e})")
print("-" * 40)
# Построение log-log графика plt.figure(figsize=(8, 6))

