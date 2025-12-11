rus_chars = "абвгдежзийклмнопрстуфхцчшщъыьэюя"


def parse_symbol(symbol, k, mode):
    """
    В зависимости от режима функция кодирует или декодирует символ.
    """
    if symbol.lower() == 'ё':
        symbol = 'е'
    if symbol.lower() in rus_chars:
        index = rus_chars.find(symbol.lower())
        if mode == "code":
            index = (index + k) % 32
        elif mode == "decode":
            index = (index - k + 32) % 32
        if symbol.lower() != symbol:
            return rus_chars[index].upper()
        return rus_chars[index]

    return symbol

def parse(mode):
    """
    В зависимости от режима функция кодирует или декодирует строку и записывает результат с ключом в файл.
    """
    k = int(input("Введите ключ: "))
    if k < 1 or k > 31:
        print("Защита от дурака")
        return
    string = input("Введите строку: ")
    new_string = ""
    for symbol in string:
        new_string += parse_symbol(symbol, k, mode)

    output= ""

    if mode == "code": 
        output = f"ОТ: {string}\nШТ для ключа {k}: " + new_string + "\n-----------------------------------------\n"
    elif mode == "decode":
        output = f"ШТ: {string}\nОТ для ключа {k}: " + new_string + "\n-----------------------------------------\n"

    with open("Cesar.txt", "a", encoding="utf-8") as f:
        f.write(output)

def hack_parse(string, k):
    """
    Функция декодирует строку по указанному ключу.
    """
    new_string = ""
    for symbol in string:
        new_string += parse_symbol(symbol, k, mode="decode")

    return f"Шифр для ключа {k}: " + new_string + "\n"

def hack():
    """
    Функция декодирует строку по всем возможным значениям ключа и записывает результат в файл.
    """
    string = input("Введите строку: ")
    lines = []
    for k in range(1, 32):
        lines.append(hack_parse(string, k))
    
    with open("Hack.txt", "w", encoding="utf-8") as f:
        f.writelines(lines)

def play():
    """
    Главная функция программы: крутит бесконечный цикл, предоставляя пользователю выбор действия.
    """
    choice = 0
    while(choice != 4):
        print("Функции программы:" \
        "\n1. Шифрование" \
        "\n2. Дешифрование" \
        "\n3. Взлом" \
        "\n4. Выход")
        choice = int(input("Выберите функцию программы: "))
        match choice:
            case 1:
                parse(mode="code")
            case 2:
                parse(mode="decode")
            case 3:
                hack()
            case 4:
                return
            

play()

# Ключ: 24
# Шифрование: грибоедовгореотума - ыиащжэьжъыжиэжклдш
# Дешифрование: шйльфавкж - асудьикто
# Взлом: юэукычбфыьфсфщчьфсчхващпцпъюэуцфыькытэъэаэысчшчсафаэьычифщчьвъэалюэукыпблфывсфщч

