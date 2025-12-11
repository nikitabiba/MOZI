from math import fabs


def first_row(n):
    return [(x**2) % n for x in range(n)]

def second_row(n, m):
    return [(x**2 - m) % n for x in range(n)]

def third_row(n, m):
    fr, sr = first_row(n), second_row(n, m)
    result = [sr[i] in fr for i in range(n)]
    
    print(f"\nРешето для модуля {n}:")
    print(f"Квадраты: {fr}")
    print(f"x²-{m}: {sr}")
    print(f"Результат: {result}")
    
    return result

def get_podozr(a, b, c, m):
    podozr = []
    start, end = int(m**0.5 + 1), int(m + 1 / 2)
    tra, trb, trc = third_row(a, m), third_row(b, m), third_row(c, m)
    for i in range(start, end + 1):
        if tra[i % a] and trb[i % b] and trc[i % c]:
            podozr.append(i)
    return podozr

def isqrt_binary(n):
    low, high = 0, n
    ans = 0
    while low <= high:
        mid = (low + high) // 2
        if mid * mid <= n:
            ans = mid
            low = mid + 1
        else:
            high = mid - 1
    return ans

def find_del_kv(a, b, c, m):
    podozr = get_podozr(a, b, c, m)
    for x in podozr:
        y = isqrt_binary(x**2 - m)
        if y**2 == x**2 - m and int(x + y) != 1 and int(x - y) != 1:
            return int(x + y), int(x - y)
        
def recurs_func(x, func, n, m):
    if n == 0:
        return x
    else:
        return recurs_func(func(x, m), func, n - 1, m)
    
def func_1(x, m):
    return (x**2 + 1) % m

def func_2(x, m):
    return ((x**2 + 1)**2 + 1) % m

def find_nod(a, b):
    while a != 0 and b != 0:
        if a > b:
            a = a % b
        else:
            b = b % a
    result = a + b
    return result

def find_del_ro(x_01, x_02, m):
    i = 1
    x1_seq = [x_01]
    x2_seq = [x_02]
    
    while True:
        x_1, x_2 = x_01, x_02
        x_1, x_2 = recurs_func(x_1, func_1, i, m), recurs_func(x_2, func_2, i, m)
        x1_seq.append(x_1)
        x2_seq.append(x_2)
        
        a = fabs(x_1 - x_2)
        nod = find_nod(a, m)
        if nod != 1 and nod != m:
            print(f"\nПоследовательность x_1: {x1_seq}")
            print(f"Последовательность x_2: {x2_seq}")
            return i, int(nod), int(m / nod)
        i += 1

def play():
    while True:
        print("\nМеню:")
        print("1. Факторизация методом квадратичного решета")
        print("2. Факторизация ро-методом Полларда")
        print("3. Выход")
        choice = input("Выберите пункт: ")
        if choice == '1':
            try:
                a = int(input("Введите a: "))
                b = int(input("Введите b: "))
                c = int(input("Введите c: "))
                m = int(input("Введите m: "))
            except:
                print("Ошибка ввода")
                continue
            result = find_del_kv(a, b, c, m)
            if result:
                p, q = result
                print(f"\nФакторизация найдена: m = {p} * {q}")
                print(f"Проверка: {p} * {q} = {p * q}")
            else:
                print("Не удалось найти факторизацию с данными параметрами")
        elif choice == '2':
            try:
                x_01 = int(input("Введите x_01: "))
                x_02 = int(input("Введите x_02: "))
                m = int(input("Введите m: "))
            except:
                print("Ошибка ввода")
                continue
            try:
                step, p, q = find_del_ro(x_01, x_02, m)
                print(f"\nФакторизация найдена на шаге {step}")
                print(f"m = {p} * {q}")
                print(f"Проверка: {p} * {q} = {p * q}")
            except:
                print("Не удалось найти факторизацию (возможно, слишком долгий процесс)")
        elif choice == '3':
            print("Выход.")
            break
        else:
            print("Неверный пункт меню")

play()