rus_chars = "абвгдежзийклмнопрстуфхцчшщъыьэюя"
rus_frequencies = ['о', 'е', 'а', 'и', 'т', 'н', 'с', 'р', 'в', 'л', 'к', 'м', 'д', 'п', 'у', 'я', 'ы', 'з', 'ь', 'б', 'г', 'ч', 'й', 'х', 'ж', 'ю', 'ш', 'ц', 'щ', 'э', 'ф']

def find_nod(a, b):
    """
    Функция для алгоритма Евклида
    """
    while a != 0 and b != 0:
        if a > b:
            a = a % b
        else:
            b = b % a
    result = a + b
    return result
    
def extended_evklid(a, b):
    """
    Функция для расширенного алгоритма Евклида
    """
    if a <= 0 or b <= 0:
        # print("Защита от дурака: при поиске НОД(a, b) a и b должны быть положительными числами")
        return None
    if a % b == 0 or b % a == 0:
        if a > b:
            return b, 0, 1
        else:
            return a, 1, 0
    if a > b:
        uvs = [[1, 0], [0, 1]]
    else:
        uvs = [[0, 1], [1, 0]]
    while a != 0 and b != 0:
        if a > b:
            q = a // b
            a %= b
        else: 
            q = b // a
            b %= a
        uvs.append([uvs[-2][0] - q * uvs[-1][0], uvs[-2][1] - q * uvs[-1][1]])
    res_d = a + b
    return res_d, uvs[-2][0], uvs[-2][1]

def find_opposite(a, m):
    """
    Функция находит обратное число по модулю
    """
    d, u, v = extended_evklid(a, m)
    answer = False
    if d == 1:
        if u < 0:
            answer = m + u
        else:
            answer = u
    else:
        return False
    return answer

def equation_solution(a, b, n):
    """
    Функция находит решения сравнения
    """
    solutions = []
    if a < 0:
        a *= -1
        b *= -1
    b %= n
    if not extended_evklid(a, n):
        return None
    d, u, v = extended_evklid(a, n)
    full_d, _, _ = extended_evklid(b, d)
    a //= full_d
    b //= full_d
    n //= full_d
    d, u, v = extended_evklid(a, n)
    if b % d != 0:
        return False
    n_d = int(n/d)
    b_d = int(b/d)
    a_d = int(a/d)
    opposite_a_d = find_opposite(a_d, n_d)
    c = opposite_a_d * b_d
    if d == 1:
        solutions.append(c % n)
    else:
        for i in range(d):
            solutions.append((c + i*n_d) % n)
    if full_d != 1:
        diff_solutions = []
        for i in range(len(solutions)):
            old = solutions.pop()
            for j in range(full_d):
                diff_solutions.append(old + n * j)
        solutions = diff_solutions
    return solutions

def system_solution(a1, b1, a2, b2, m):
    """
    Функция находит решения системы сравнений
    """
    a = a1 - a2
    b = b1 - b2
    x_solutions = equation_solution(a, b, m)
    if not x_solutions:
        return None
    y_solutions = []
    for x in x_solutions:
        y_solutions.append((b1 - a1*x) % m)
    return x_solutions, y_solutions

def parse_symbol(symbol, a, b, mode):
    """
    Кодирует или декодирует один символ
    """
    if find_nod(a, 32) != 1 or a < 0:
        # print("a не является взаимнопростым с 32 или меньше 0")
        return None
    if b > 31 or b < 0:
        # print("b не может быть больше 31 или меньше 0")
        return None
    if symbol.lower() == 'ё':
        symbol = 'е'
    if symbol.lower() in rus_chars:
        index = rus_chars.find(symbol.lower())
        if mode == "code":
            index = (a * index + b) % 32
        elif mode == "decode":
            opposite_a = find_opposite(a, 32)
            index = opposite_a * (index - b) % 32
        if symbol.lower() != symbol:
            return rus_chars[index].upper()
        return rus_chars[index]
    return symbol

def parse(string, a, b, mode):
    """
    Кодирует или декодирует строку
    """
    new_string = ""
    for symbol in string:
        char = parse_symbol(symbol, a, b, mode)
        if not char:
            return None
        new_string += char
    return new_string

def get_frequencies(string):
    """
    Получить список символов, отсортированных по частоте по убыванию
    """
    frequencies_dict = {}
    for symbol in string:
        if symbol.lower() == 'ё':
            symbol = 'е'
        if symbol.lower() not in rus_chars:
            continue
        if symbol in frequencies_dict:
            frequencies_dict[symbol] += 1
        else:
            frequencies_dict[symbol] = 1
    frequencies_dict = {k: v for k, v in sorted(frequencies_dict.items(), key=lambda item: item[1], reverse=True)}
    frequencies = [k for k, v in frequencies_dict.items()]
    return frequencies, frequencies_dict

def hack(string, path=r"C:\Users\csr10\OneDrive\Рабочий стол\Work\Learn\MOZI\afine\afine.txt"):
    """
    'Умный' взлом
    """
    keys = []
    freqs, freqs_dict = get_frequencies(string)
    for i in range(0, len(freqs) - 1):
        b1 = rus_chars.find(freqs[i].lower())
        b2 = rus_chars.find(freqs[i + 1].lower())
        for k in range(0, 26):
            a1 = rus_chars.find(rus_frequencies[k].lower())
            for l in range(k + 1, k + 5):
                a2 = rus_chars.find(rus_frequencies[l].lower())
                if system_solution(a1, b1, a2, b2, 32):
                    a_answers, b_answers = system_solution(a1, b1, a2, b2, 32)
                elif system_solution(a1, b2, a2, b1, 32):
                    a_answers, b_answers = system_solution(a1, b2, a2, b1, 32)
                else:
                    continue
                for j in range(len(a_answers)):
                    keys.append([a_answers[j], b_answers[j]])
    fl = f"{string}\n" + ('-'*len(string)+'\n')*3
    lines_to_write = [fl]
    for key in keys:
        if parse(string, key[0], key[1], "decode"):
            lines_to_write.append(f"Ключ: {key}\n{parse(string, key[0], key[1], 'decode')}\n{'-'*len(string)}\n")
        else:
            continue
        with open(path, "w", encoding="utf-8") as f:
            f.writelines(lines_to_write)

def tupoi_hack(string):
    """
    Взлом в лоб
    """
    keys = []
    for i in range(1, 32):
        for j in range(1, 32):
            keys.append([i, j])
    for key in keys:
        parse(string, key[0], key[1], "decode")

def read_file(path=r"C:\Users\csr10\OneDrive\Рабочий стол\Work\Learn\MOZI\afine\afine.txt", skip_lines=4, chunk_size=15):
    """
    Функция для чтения файла
    """
    with open(path, 'r', encoding='utf-8') as file:
        for _ in range(skip_lines):
            next(file, None)
        while True:
            lines = []
            for _ in range(chunk_size):
                line = file.readline()
                if not line:
                    break
                lines.append(line)
            if not lines:
                print("Конец файла достигнут.")
                break
            print("="*50)
            for line in lines:
                print(line.rstrip())
            skip_lines += len(lines)
            while True:
                response = input("\nПродолжить? (y/n): ").lower().strip()
                if response == 'y':
                    break
                elif response == 'n':
                    print("Конец взлома")
                    return
                else:
                    print("Пожалуйста, введите 'y' или 'n'.")

def play():
    """
    Основная функция(интерфейс) программы
    """
    choice = 0
    while(choice != 7):
        print("Функции программы:" \
        "\n1. Расширенный алгоритм Евклида для чисел a и b" \
        "\n2. Найти обратный элементb: a*b = 1(mod m)" \
        "\n3. Решить сравнение вида ax = b(mod m)" \
        "\n4. Решить систему сравнений вида  a1*x + y = b1(mod m), a2*x + y = b2(mod m)" \
        "\n5. Вывести частоту символов в тексте" \
        "\n6. Взлом" \
        "\n7. Выход")
        choice = int(input("Выберите функцию программы: "))
        match choice:
            case 1:
                a = int(input("Введите a: "))
                b = int(input("Введите b: "))
                try:
                    d, u, v = extended_evklid(a, b)
                except:
                    print("Защита от дурака: некорректные данные")
                else:
                    print(f"НОД({a}, {b}) = {d}")
                    print(f"{d} = {u}*a + {v}*b")
                print()
            case 2:
                a = int(input("Введите a: "))
                m = int(input("Введите m: "))
                try:
                    opposite_a = find_opposite(a, m)
                except:
                    print("Защита от дурака: элемент не обратим")
                else:
                    if opposite_a == False:
                        print("Защита от дурака: элемент не обратим")
                    else:
                        print(f"Обратный элемент: {opposite_a}")
                print()
            case 3:
                a = int(input("Введите a: "))
                b = int(input("Введите b: "))
                m = int(input("Введите m: "))
                try:
                    solutions = equation_solution(a, b, m)
                    print(f"Решения сравнения {a}x = {b}(mod {m}):")
                    for solution in solutions:
                        print(f"{solution}(mod {m})")
                except:
                    print("Защита от дурака: сравнение не имеет решений")
                print()
            case 4:
                a1 = int(input("Введите a1: "))
                b1 = int(input("Введите b1: "))
                a2 = int(input("Введите a2: "))
                b2 = int(input("Введите b2: "))
                m = int(input("Введите m: "))
                
                try:
                    x_solutions, y_solutions = system_solution(a1, b1, a2, b2, m)
                except:
                    print("Защита от дурака: система не имеет решений")
                else:
                    print("Решения системы сравнений:")
                    for i in range(len(x_solutions)):
                        print(f"x, y = ({x_solutions[i]}, {y_solutions[i]})")
                print()
            case 5:
                string = input("Введите текст: ")
                
                try:
                    freqs, freqs_dict = get_frequencies(string)
                except:
                    print("Защита от дурака")
                else:
                    print("Символ : Частота символа")
                for symbol, freq in freqs_dict.items():
                    print(f"{symbol} | {round(freq / len(string), 5)}")
                print()
            case 6:
                string = input("Введите текст: ")
                hack(string)
                read_file()
                print()
            case 7:
                return
            
play()