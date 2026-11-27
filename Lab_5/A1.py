import re

def delete_parentheses(word):
    while '(' in word:
        # удаляем скобки
        word = re.sub(r'\([^()]*\)', '', word)

    # удаляем пробелы перед знаками препинания
    word = re.sub(r'\s+([.,?!:])', r'\1', word)
    # удаляем повторяющиеся пробелы
    word = re.sub(r'\s+', ' ', word)
    return word

def main():

    word = input("Введите строку: ")
    word = delete_parentheses(word)
    print("Ваша строка без скобок: ", word)

main()