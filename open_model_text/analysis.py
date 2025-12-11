import math
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator


rus_chars = "абвгдежзийклмнопрстуфхцчшщъыьэюя"

def clear_string(string):
    """
    Функция очищает текст от лишних символов
    """
    for i in range(len(string)):
        if string[i].lower() == 'ё':
            string = string[:i] + 'е' + string[i+1:]
    return ''.join([c for c in string.lower() if c in rus_chars])

def split_string(string, k):
    """
    Функция разбивает текст на n-граммы
    """
    ngrams = []
    for i in range(len(string) - k + 1):
        ngrams.append(string[i:i+k])
    return ngrams

def get_frequencies(string, k):
    """
    Функция возвращает частоты встречаемости n-грамм
    """
    frequencies_dict = {}
    ngrams = split_string(clear_string(string), k)
    for ngram in ngrams:
        if ngram in frequencies_dict:
            frequencies_dict[ngram] += 1
        else:
            frequencies_dict[ngram] = 1
    frequencies_dict = {k: round(v / len(ngrams), 4) for k, v in sorted(frequencies_dict.items(), key=lambda item: item[1], reverse=True)}
    frequencies = [v for k, v in frequencies_dict.items()]
    return frequencies, frequencies_dict

def entropy(string, k):
    """
    Функция возвращает Hk(T) / k
    """
    frequencies, frequencies_dict = get_frequencies(string, k)
    return -sum([p * math.log(p, 2) for p in frequencies]) / k

def ks_entropy(string, end=6):
    """
    Функция возвращает список пар (k, Hk(T) / k)
    """
    entropy_list = []
    for k in range(1, end):
        entropy_list.append((k, entropy(string, k)))
    return entropy_list

def print_text_analysis(string):
    """
    Функция делает цифровой отпечаток текста
    """
    lines_to_write = ["Текст: " + string + "\n\n" + "Частоты n-грамм:\n"]
    for k in range(1, 6):
        new_string = f"Частоты для n-грамм длины {k}:\n"
        freqs, freqs_dict = get_frequencies(string, k)
        for k, v in freqs_dict.items():
            new_string += f"{k}: {v}\n"
        lines_to_write.append(new_string)
    ks_entropy_list = ks_entropy(string)
    lines_to_write.append("\nk : Hk(T) / k:\n")
    for k in ks_entropy_list:
        lines_to_write.append(f"{k[0]} : {k[1]:.3f}\n")
    with open(r"C:\Users\csr10\OneDrive\Рабочий стол\Work\Learn\MOZI\open_model_text\analysis.txt", "w", encoding="utf-8") as f:
        f.writelines(lines_to_write)

def plot_graph(string):
    """
    Функция выводит график зависимости Hk(T) / k от k
    """
    ks_entropy_list = ks_entropy(string)
    ks = [k[0] for k in ks_entropy_list]
    entropys = [k[1] for k in ks_entropy_list]
    fig, ax = plt.subplots()
    ax.plot(ks, entropys, 'r-', marker='o', markersize=5, markerfacecolor='red')
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    for k, entropy in zip(ks, entropys):
        ax.annotate(f'({k}, {entropy:.2f})', 
                   xy=(k, entropy),
                   xytext=(5, 5),
                   textcoords='offset points',
                   fontsize=8,
                   alpha=0.7)
    plt.xlabel("k")
    plt.ylabel("Hk(T) / k")
    plt.legend(["График зависимости Hk(T) / k от k"])
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.show()

def play():
    """
    Основная функция(интерфейс) программы
    """
    choice = 0
    while(choice != 3):
        print("Функции программы:" \
        "\n1. Сделать цифровой отпечаток текста" \
        "\n2. Вывести график зависимости Hk(T) / k от k" \
        "\n3. Выход")
        choice = int(input("Выберите функцию программы: "))
        match choice:
            case 1:
                print_text_analysis(input("Введите текст: "))
            case 2:
                plot_graph(input("Введите текст: "))
            case 3:
                return

play()