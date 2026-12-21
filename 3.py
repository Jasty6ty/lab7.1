import numpy as np
from scipy.optimize import minimize

mu = np.array([0.10, 0.12, 0.15])
sigma = np.array([
    [0.04, 0.01, 0.00],
    [0.01, 0.09, 0.02],
    [0.00, 0.02, 0.16],
])

#целевая функция
def portfolio_variance(w):
    return w.T @ sigma @ w

#ограничения
с = [
    {'type': 'eq', 'fun': lambda w: np.sum(w) - 1},
    {'type': 'ineq', 'fun': lambda w: mu @ w - 0.12}
]

#запрет коротких продаж
gran = [(0, None) for _ in range(len(mu))]

#начальное приближение
w0 = np.array([1/3, 1/3, 1/3])

#решение задачи
result = minimize(
    portfolio_variance,
    w0,
    method='SLSQP',
    bounds=gran,
    constraints=с
)

print("Статус:", result.message)
print("Оптимальные веса w:", np.round(result.x, 4))
print("Минимальная дисперсия:", round(result.fun, 6))
print("Ожидаемая доходность портфеля:", round(mu @ result.x, 4))
print("Сумма весов:", round(np.sum(result.x), 4))