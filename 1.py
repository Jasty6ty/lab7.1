import numpy as np
from scipy.optimize import linprog

#целевая функция
c = [-29, -45, 0, 0]

#ограничения-неравенства
a1 = [
    [1, -1, -3, 0]
]
b1 = [5]

#ограничения-равенства
a2 = [
    [2, 8, 1, 0],
    [4, 4, 0, 1]
]
b2 = [60, 60]

#границы
gran = [
    (0, None),
    (0, 5),
    (0, 0.5),
    (-3, None)
]

#решение
result = linprog(c, A_ub=a1, b_ub=b1, A_eq=a2, b_eq=b2, bounds=gran, method='highs')

print("Статус:", result.message)
print("Оптимальные значения x:", np.round(result.x, 4))
print("Максимальная прибыль:", round(-result.fun, 4))