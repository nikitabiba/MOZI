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

def decode_askii_code(code):
    text = ""
    # for i in range(0, len(code) - 1, 2):
    #     text += code[i:i+2]
    # return text
    return code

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

def decode_blocks(blocks, d, n):
    new_blocks = []
    for block in blocks.split(' '):
        new_blocks.append(pow(int(block), d) % n)
    return new_blocks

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

def factorize(n):
    dels = []
    for i in range(2, n):
        if n % i == 0 and (i, n // i) not in dels and (n // i, i) not in dels:
            dels.append((i, n // i))
    return dels

def hack(C, e, n):
    dels = factorize(n)
    if not dels:
        print("Не удалось факторизовать n")
        return
    
    for p, q in dels:
        if is_prime(p) and is_prime(q):
            phi = (p - 1) * (q - 1)
            d = extended_evklid(e, phi)[1] % phi
            decrypted = decode(C, {'d' : d, 'n' : n})
            print(f"Найдены простые множители: p={p}, q={q}")
            print(f"Приватный ключ d={d}")
            print(f"Дешифрованное сообщение: {decrypted}")
            return

def play():
    while True:
        print("\nМеню:\n1. Факторизация n\n2. Взлом кода с выводом ключей\n3. Выход")
        choice = input("Выберите пункт: ")
        if choice=='1':
            try:
                n = int(input("Введите число n: "))
            except:
                print("Ошибка ввода")
                continue
            dels = factorize(n)
            for p, q in dels:
                print(f"p={p}, q={q}")
        elif choice=='2':
            try:
                encrypted = input("Введите зашифрованное сообщение: ")
                e = int(input("Введите e: "))
                n = int(input("Введите n: "))
            except:
                print("Ошибка ввода")
                continue
            hack(encrypted, e, n)
        elif choice=='3':
            print("Выход.")
            break
        else:
            print("Неверный пункт меню")

play()