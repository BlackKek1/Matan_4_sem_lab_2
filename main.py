import numpy as np
import matplotlib.pyplot as plt

X_MIN = -2 * np.pi
X_MAX = 2 * np.pi

per_general = 4 * np.pi
per_cos_sin = 8 * np.pi
x_vals = np.linspace(X_MIN, X_MAX, 1000)


# Исходная функция
def f_original(x):
  return np.sin(x) if 0 <= x < np.pi else 0.0


# Функция для четного продолжения
def f_even_continuation(x):
  x_mod = (x + 4 * np.pi) % (8 * np.pi) - 4 * np.pi
  if x_mod < 0:
    return f_original(-x_mod)
  else:
    return f_original(x_mod)


# Функция для нечетного продолжения
def f_odd_continuation(x):
  x_mod = (x + 4 * np.pi) % (8 * np.pi) - 4 * np.pi
  if x_mod < 0:
    return -f_original(-x_mod)
  else:
    return f_original(x_mod)


# Коэфы общего ряда Фурье
def a0_general():
  return 1.0 / np.pi


# Коэфы общего ряда Фурье
def an_general(n):
  if n == 0: return a0_general()
  if n == 2: return 0

  s1 = (1 - np.cos((2 + n) / 2 * np.pi)) / (2 + n)
  s2 = (1 - np.cos((2 - n) / 2 * np.pi)) / (2 - n)
  return (1.0 / (2 * np.pi)) * (s1 + s2)


# Коэфы общего ряда Фурье
def bn_general(n):
  if n == 2: return 1.0 / 4

  s1 = np.sin((2 - n) / 2 * np.pi) / (2 - n)
  s2 = np.sin((2 + n) / 2 * np.pi) / (2 + n)
  return (1.0 / (2 * np.pi)) * (s1 - s2)


# Сумма общего ряда Фурье
def sum_general(x, n):
  s = a0_general() / 2
  for i in range(1, n + 1):
    s += an_general(i) * np.cos(i * x / 2) + bn_general(i) * np.sin(i * x / 2)
  return s


# Коэфы ряда по косинусам
def a0_cos():
  return 1.0 / np.pi


# Коэфы ряда по косинусам
def an_cos(n):
  if n == 0: return a0_cos()
  if n == 4: return 0.0

  s1 = (1 - np.cos((4 + n) / 4 * np.pi)) / (4 + n)
  s2 = (1 - np.cos((4 - n) / 4 * np.pi)) / (4 - n)
  return (1.0 / np.pi) * (s1 + s2)


# Сумма ряда по косинусам
def sum_cos(x, n):
  s = a0_cos() / 2
  for i in range(1, n + 1):
    s += an_cos(i) * np.cos(i * x / 4)
  return s


# Коэфы ряда по синусам
def bn_sin(n):
  if n == 4: return 1.0 / 4

  s1 = np.sin((4 - n) / 4 * np.pi) / (4 - n)
  s2 = np.sin((4 + n) / 4 * np.pi) / (4 + n)
  return (1.0 / np.pi) * (s1 - s2)


# Сумма ряда по синусам
def sum_sin(x, n):
  s = 0.0
  for i in range(1, n + 1):
    s += bn_sin(i) * np.sin(i * x / 4)
  return s


n_list = [3, 10, 30]

for f, sum_func, title in zip(
    [f_original, f_even_continuation, f_odd_continuation],
    [sum_general, sum_cos, sum_sin],
    ['Общий ряд Фурье', 'Ряд по косинусам', 'Ряд по синусам']
):
  plt.figure(figsize=(10, 5))
  y_orig = [f(x) for x in x_vals]
  for n in n_list:
    y = [sum_func(x, n) for x in x_vals]
    plt.plot(x_vals, y, label=f'Сумма ряда при n = {n}')
  plt.plot(x_vals, y_orig, label=f'Приближаемая функция')
  plt.title(title)
  plt.xlabel('x')
  plt.ylabel('Сумма ряда')
  plt.legend()
  plt.grid(True)
  plt.xlim(X_MIN, X_MAX)
  plt.ylim(-2, 2)
  plt.show()
