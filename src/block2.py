import numpy as np
import matplotlib.pyplot as m

print("========== ПР 11-12 | Блок 2 (Варіант 1): Інтервальне групування ==========")
np.random.seed(42)
n = 200

# 1. Генерація вибірки: 95% N(150, 20^2) + 5% сплесків U(200, 300)
data = np.concatenate([
    np.random.normal(150, 20, 190),
    np.random.uniform(200, 300, 10)
])

# 2-3. Формула Стерджеса (k = 8) та побудова інтервального ряду
k = int(1 + np.floor(3.322 * np.log10(n)))
counts, edges = np.histogram(data, bins=k)
h = edges[1] - edges[0]
midpoints = (edges[:-1] + edges[1:]) / 2
w_i = counts / n
p_i = w_i / h

print(f"Кількість інтервалів k = {k}, крок h = {h:.2f} мс")
print(f"{'Інтервал':<18} | {'xi':<7} | {'ni':<4} | {'wi':<6} | {'pi':<7}")
print("-" * 55)
for i in range(k):
    interval_str = f"[{edges[i]:.1f}; {edges[i+1]:.1f})"
    print(f"{interval_str:<18} | {midpoints[i]:<7.2f} | {counts[i]:<4d} | {w_i[i]:<6.3f} | {p_i[i]:<7.5f}")

# 4-6. Згруповані та незгруповані оцінки
x_ungrp = np.mean(data)
s2_ungrp = np.var(data, ddof=1)

x_grp = np.sum(counts * midpoints) / n
s2_grp = np.sum(counts * (midpoints - x_grp)**2) / (n - 1)

print(f"\nНезгруповані: x_bar = {x_ungrp:.2f}, S^2 = {s2_ungrp:.2f}")
print(f"Згруповані:   x_grp = {x_grp:.2f}, S^2_grp = {s2_grp:.2f}")
print(f"Похибка середнього: {abs(x_ungrp - x_grp):.2f} мс | Похибка дисперсії: {abs(s2_ungrp - s2_grp):.2f}")

# 5. Гістограма щільності та полігон частот
m.figure(figsize=(8, 4))
m.hist(data, bins=k, density=True, alpha=0.6, color='skyblue', edgecolor='black', label='Гістограма щільності')
m.plot(midpoints, p_i, marker='o', color='red', lw=2, label='Полігон частот')
m.title('ПР 11-12 | Блок 2: Розподіл затримок мікросервісу А')
m.xlabel('Затримка (мс)')
m.ylabel('Щільність відносної частоти')
m.grid(True, linestyle='--')
m.legend()
m.show()
