import re

def get_abbreviation(words):
    return re.sub(r'[^A-Z]', '', words)

def main():
    words = input('Введите слова для аббревиатуры: ');
    abbreviation = get_abbreviation(words)
    print('Аббревиатура:', abbreviation)

main()
    