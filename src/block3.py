import numpy as np
import matplotlib.pyplot as m

print("========== ПР 11-12 | Блок 3: Детекція та фільтрація викидів ==========")
np.random.seed(42)
data_base = np.concatenate([np.random.normal(150, 20, 190), np.random.uniform(200, 300, 10)])

# 1. Додавання 10 аномальних значень > x_bar + 5*S
mean_base = np.mean(data_base)
std_base = np.std(data_base, ddof=1)
anomalies = np.random.uniform(mean_base + 5.2 * std_base, mean_base + 7 * std_base, 10)
data_dirty = np.concatenate([data_base, anomalies])

# 2. Характеристики спотвореної вибірки
x_dirty = np.mean(data_dirty)
S_dirty = np.std(data_dirty, ddof=1)
med_dirty = np.median(data_dirty)
q1, q3 = np.percentile(data_dirty, [25, 75])
iqr_dirty = q3 - q1

# 3. Межі правила Boxplot
low_bound = q1 - 1.5 * iqr_dirty
high_bound = q3 + 1.5 * iqr_dirty
outliers_found = data_dirty[(data_dirty < low_bound) | (data_dirty > high_bound)]

# 4. Очищення вибірки
data_clean = data_dirty[(data_dirty >= low_bound) & (data_dirty <= high_bound)]
x_clean = np.mean(data_clean)
S_clean = np.std(data_clean, ddof=1)
med_clean = np.median(data_clean)

print(f"До очищення (n={len(data_dirty)}):  x_bar = {x_dirty:.2f}, S = {S_dirty:.2f}, Медіана = {med_dirty:.2f}, IQR = {iqr_dirty:.2f}")
print(f"Межі фільтрації: [{low_bound:.2f}; {high_bound:.2f}] | Виявлено викидів: {len(outliers_found)}")
print(f"Після очищення (n={len(data_clean)}): x_bar = {x_clean:.2f}, S = {S_clean:.2f}, Медіана = {med_clean:.2f}")
print(f"Зсув середнього: {abs(x_dirty - x_clean):.2f} мс | Зсув медіани: {abs(med_dirty - med_clean):.2f} мс")

# Побудова Boxplot
m.figure(figsize=(8, 3))
m.boxplot(data_dirty, orientation='horizontal', patch_artist=True, boxprops=dict(facecolor='lightcoral'))
m.title('ПР 11-12 | Блок 3: Boxplot вибірки з аномаліями')
m.xlabel('Затримка (мс)')
m.grid(True, linestyle='--')
m.show()
