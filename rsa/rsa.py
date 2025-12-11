import random


russian_alphabet_dict_c_i = {
    'А': 10, 'Б': 11, 'В': 12, 'Г': 13, 'Д': 14, 'Е': 15, 'Ж': 16, 'З': 17,
    'И': 18, 'Й': 19, 'К': 20, 'Л': 21, 'М': 22, 'Н': 23, 'О': 24, 'П': 25,
    'Р': 26, 'С': 27, 'Т': 28, 'У': 29, 'Ф': 30, 'Х': 31, 'Ц': 32, 'Ч': 33,
    'Ш': 34, 'Щ': 35, 'Ъ': 36, 'Ы': 37, 'Ь': 38, 'Э': 39, 'Ю': 40, 'Я': 41,
    ' ': 99,
}

russian_alphabet_dict_i_c = {
    10: 'А', 11: 'Б', 12: 'В', 13: 'Г', 14: 'Д', 15: 'Е', 16: 'Ж', 17: 'З',
    18: 'И', 19: 'Й', 20: 'К', 21: 'Л', 22: 'М', 23: 'Н', 24: 'О', 25: 'П',
    26: 'Р', 27: 'С', 28: 'Т', 29: 'У', 30: 'Ф', 31: 'Х', 32: 'Ц', 33: 'Ч',
    34: 'Ш', 35: 'Щ', 36: 'Ъ', 37: 'Ы', 38: 'Ь', 39: 'Э', 40: 'Ю', 41: 'Я',
    99: ' '
}

def pow(n, s):
    if (s == 0):
        return 1
    p = pow(n, s // 2)
    p *= p
    if (s % 2):
        p *= n
    return p

def gen_askii_code(text):
    code = ""
    for c in text:
        temp_c = c.upper()
        if temp_c in russian_alphabet_dict_c_i.keys():
            code += str(russian_alphabet_dict_c_i[temp_c])
    return code

def decode_askii_code(code):
    text = ""
    for i in range(0, len(code) - 1, 2):
        if int(code[i:i+2]) not in russian_alphabet_dict_i_c.keys():
            text += '?'
        else:
            text += russian_alphabet_dict_i_c[int(code[i:i+2])]
    return text

def get_blocks(code, n):
    blocks = []
    i = 0
    
    while i < len(code):
        curr_block_len = 1
        current_num = int(code[i])
        
        while i + curr_block_len < len(code) and int(code[i:i + curr_block_len + 1]) <= n:
            curr_block_len += 1
            current_num = int(code[i:i + curr_block_len])
        
        next_index = i + curr_block_len
        if next_index < len(code) and code[next_index] == '0':
            curr_block_len -= 1
            current_num = int(code[i:i + curr_block_len])
        
        blocks.append(current_num)
        i += curr_block_len
    
    return blocks

def code_blocks(blocks, e, n):
    new_blocks = []
    for block in blocks:
        new_blocks.append(pow(block, e) % n)
    return new_blocks

def decode_blocks(blocks, d, n):
    new_blocks = []
    for block in blocks.split(' '):
        new_blocks.append(pow(int(block), d) % n)
    return new_blocks

def code(text, keys):
    askii_code = gen_askii_code(text)
    blocks = get_blocks(askii_code, keys['n'])
    code = code_blocks(blocks, keys['e'], keys['n'])
    return " ".join(map(str, code))

def decode(text, keys):
    blocks = decode_blocks(text, keys['d'], keys['n'])
    text = decode_askii_code(''.join(map(str, blocks)))
    return text

def find_nod(a, b):
    while b:
        a, b = b, a % b
    return a

def extended_evklid(a, b):
    if a <= 0 or b <= 0:
        print("Ошибка: a и b должны быть положительными")
        return None
    if b == 0:
        return a, 1, 0
    x2, x1, y2, y1 = 1, 0, 0, 1
    while b > 0:
        q = a // b
        a, b = b, a - q * b
        x2, x1 = x1, x2 - q * x1
        y2, y1 = y1, y2 - q * y1
    return a, x2, y2

def modinv(a, m):
    g, x, _ = extended_evklid(a, m)
    if g != 1:
        print("Ошибка: обратного элемента не существует")
        return None
    return x % m

def is_prime(n):  
    if n < 2:
        return False
    i = 2  
    while i * i <= n:  
        if n % i == 0:  
            return False  
        i += 1  
    return True

def gen_keys(p, q):
    if not (is_prime(p) and is_prime(q)):
        print("Ошибка: p и q должны быть простыми числами")
        return []
    if p == q:
        print("Ошибка: p и q не должны быть равны")
        return []
    n = p*q
    phi = (p-1)*(q-1)
    keys = []
    used_e = set()
    while len(keys) < 3:
        e = random.randrange(3, phi, 2)
        if find_nod(e, phi) == 1 and e not in used_e:
            d = modinv(e, phi)
            if d:
                keys.append({'e': e, 'd': d, 'n': n})
                used_e.add(e)
    return keys

def gen_key(e, p, q):
    if not (is_prime(p) and is_prime(q)):
        print("Ошибка: p и q должны быть простыми числами")
        return []
    if p == q:
        print("Ошибка: p и q не должны быть равны")
        return []
    n = p*q
    phi = (p-1)*(q-1)
    print(f"Ключ: d = {modinv(e, (p-1)*(q-1))}, n = {p*q}")

def play():
    keys_list = []
    while True:
        print("\nМеню:\n1. Генерация 3 ключей RSA\n2. Шифрование строки\n3. Расшифрование строки\n4. Генерация ключа(d)\n5. Выход")
        choice = input("Выберите пункт: ")
        if choice=='1':
            try:
                p = int(input("Введите простое число p: "))
                q = int(input("Введите простое число q: "))
            except:
                print("Ошибка ввода")
                continue
            keys_list = gen_keys(p,q)
            for i,k in enumerate(keys_list,1):
                print(f"Ключ #{i}: e={k['e']}, d={k['d']}, n={k['n']}")
        elif choice=='2':
            message = input("Введите строку для шифрования: ")
            e, d, n = map(int, input("Введите e, d, n через пробел: ").split())
            encrypted = code(message, {'e' : e, 'd' : d, 'n' : n})
            print("Зашифрованное число:")
            print(encrypted)
        elif choice=='3':
            try:
                merged_number = input("Введите зашифрованное сообщение: ")
                d = int(input("Введите d: "))
                n = int(input("Введите n: "))
            except:
                print("Ошибка ввода")
                continue
            decrypted = decode(merged_number, {'d' : d, 'n' : n})
            print("Расшифрованная строка:", decrypted)
        elif choice=='4':
            try:
                e, p, q = map(int, input("Введите e, p, q через пробел: ").split())
                gen_key(e, p, q)
            except:
                print("Ошибка ввода")
        elif choice=='5':
            print("Выход.")
            break
        else:
            print("Неверный пункт меню")

play()