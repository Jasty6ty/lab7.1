import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

weights = np.array([20, 30, 40, 25, 15, 35, 10, 45, 50, 20])
values  = np.array([40, 60, 70, 50, 30, 65, 20, 80, 90, 35])
capacity = 100
n = len(weights)

#целевая функция
c = -values

integral = np.ones(n)

#ограничения на значения
gran = Bounds(0, 1)
# Ограничение на вес
ves = LinearConstraint(weights, lb=-np.inf, ub=capacity)

# Решение задачи
result = milp(c=c, constraints=ves, integrality=integral, bounds=gran)
x_opt = np.round(result.x).astype(int)
selected_items = np.where(x_opt == 1)[0]

print("Статус:", result.message)
print("Бинарный вектор x:", x_opt)
print("Индексы выбранных предметов (с 0):", selected_items)
print("Суммарный вес:", weights @ x_opt, "кг")
print("Максимальная ценность:", int(-result.fun))