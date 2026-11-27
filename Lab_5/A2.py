import re

def print_formatted_text(text):
    text = re.sub(r'\s+', ' ', text)
    sentenses = re.split(r'(?<=[?!.])\s+', text)

    for sentense in sentenses:
        print(sentense)

    print('Предложений в тексте:', len(sentenses))

def main():
    text = input("Введите текст: ")
    print_formatted_text(text)

main()