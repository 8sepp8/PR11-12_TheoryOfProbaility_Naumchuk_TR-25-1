import numpy as np
import matplotlib.pyplot as m

print("========== ПР 11-12 | Блок 4 (Варіант 6): Виділення пам'яті в JVM (GC) ==========")
np.random.seed(42)
n = 180

# Симуляція виділення пам'яті в JVM (правосторонній асиметричний розподіл, МБ)
jvm_alloc = np.random.lognormal(mean=4.5, sigma=0.45, size=n)

x_bar = np.mean(jvm_alloc)
S_std = np.std(jvm_alloc, ddof=1)
V_coeff = (S_std / x_bar) * 100
median = np.median(jvm_alloc)
symmetry_ratio = x_bar / median

print(f"Середнє (x_bar): {x_bar:.2f} МБ")
print(f"Стандартне відхилення (S): {S_std:.2f} МБ")
print(f"Коефіцієнт варіації (V): {V_coeff:.2f}%")
print(f"Медіана: {median:.2f} МБ")
print(f"Відношення середнє/медіана: {symmetry_ratio:.3f} (>1 означає правосторонню асиметрію)")

m.figure(figsize=(8, 4))
m.hist(jvm_alloc, bins=12, color='mediumseagreen', edgecolor='black', alpha=0.75)
m.axvline(x_bar, color='red', linestyle='--', lw=2, label=f'Середнє: {x_bar:.1f} МБ')
m.axvline(median, color='blue', linestyle=':', lw=2, label=f'Медіана: {median:.1f} МБ')
m.title('ПР 11-12 | Блок 4: Розподіл виділення пам’яті в JVM')
m.xlabel('Обсяг пам’яті (МБ)')
m.ylabel('Частота')
m.grid(True, linestyle='--')
m.legend()
m.show()
