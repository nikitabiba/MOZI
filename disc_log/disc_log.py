def pow(n, s):
    if (s == 0):
        return 1
    p = pow(n, s // 2)
    p *= p
    if (s % 2):
        p *= n
    return p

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

def get_k(p):
    return isqrt_binary(p) + 1

def check(list_y, list_z):
    for i in range(len(list_y)):
        for j in range(len(list_z)):
            if list_y[i] == list_z[j]:
                return i + 1, j + 1
    return -1, -1

def find_ij(a, b, p):
    k = get_k(p)
    n = 1
    list_y, list_z = [], []
    while True:
        list_y.append((pow(a, (n*k))) % p)
        list_z.append((b * (pow(a, n))) % p)
        i, j = check(list_y, list_z)
        if i != -1:
            print(f"Найдено совпадение: y_i = {list_y[i-1]}, z_i = {list_z[j-1]}\nk = {k}, (i, j) = ({i}, {j})")
            return i * k - j
        n += 1

def play():
    while True:
        print("\nМеню:")
        print("1. Поиск дискретного логарифма")
        print("2. Выход")
        choice = input("Выберите пункт: ")
        if choice == '1':
            try:
                a = int(input("Введите a: "))
                b = int(input("Введите b: "))
                p = int(input("Введите p: "))
            except:
                print("Ошибка ввода")
                continue
            try:
                x = find_ij(a, b, p)
                print(f"Найден дискретный логарифм: x = {x}")
                print(f"Проверка: {a}^{x} mod {p} = {pow(a, x) % p}")
                if (a**x) % p == b:
                    print("Проверка успешна: результат совпадает с b")
                else:
                    print(f"Примечание: результат {pow(a, x) % p}, ожидалось {b}")
            except:
                print("Не удалось найти дискретный логарифм")
        elif choice == '2':
            print("Выход.")
            break
        else:
            print("Неверный пункт меню")

play()