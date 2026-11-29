import numpy as np
import matplotlib.pyplot as m

print("========== ПР 11-12 | Блок 1: Незгрупована вибірка та ECDF ==========")
X_raw = np.array([
    23.4, 18.2, 25.1, 21.0, 18.2, 29.5, 23.4, 21.0, 27.8, 18.2,
    23.4, 25.1, 31.0, 21.0, 23.4, 19.8, 27.8, 23.4, 21.0, 25.1
])
n = len(X_raw)

# 1. Ранжований варіаційний ряд
X_sorted = np.sort(X_raw)
print("Ранжований ряд:", X_sorted)

# 2. Статистичний розподіл
vals, counts = np.unique(X_sorted, return_counts=True)
rel_freqs = counts / n
print("\nxi\t| ni\t| wi")
print("-" * 25)
for x, c, w in zip(vals, counts, rel_freqs):
    print(f"{x:<7.1f}\t| {c:<4d}\t| {w:.2f}")

# 3. Емпіричні числові характеристики
x_mean = np.mean(X_raw)
s2_biased = np.var(X_raw, ddof=0)
S2_unbiased = np.var(X_raw, ddof=1)
S_std = np.std(X_raw, ddof=1)
median = np.median(X_raw)
mode = vals[np.argmax(counts)]
R_range = X_sorted[-1] - X_sorted[0]
V_coeff = (S_std / x_mean) * 100

print(f"\nСереднє (x_bar): {x_mean:.2f} мс")
print(f"Вибіркова дисперсія (s^2): {s2_biased:.2f}")
print(f"Виправлена дисперсія (S^2): {S2_unbiased:.2f}")
print(f"Стандартне відхилення (S): {S_std:.2f} мс")
print(f"Медіана: {median:.2f} мс | Мода: {mode:.2f} мс")
print(f"Розмах (R): {R_range:.2f} мс | Коефіцієнт варіації (V): {V_coeff:.2f}%")

# 4. Графік емпіричної функції розподілу (ECDF)
y_ecdf = np.arange(1, n + 1) / n
m.figure(figsize=(8, 4))
m.step(X_sorted, y_ecdf, where='post', color='blue', lw=2, label='F*(x)')
m.title('ПР 11-12 | Блок 1: Емпірична функція розподілу (ECDF)')
m.xlabel('Затримка (мс)')
m.ylabel('F*(x)')
m.grid(True, linestyle='--')
m.legend()
m.show()
