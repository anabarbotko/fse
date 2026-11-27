import sys
import re

# переводим строки типа 3А в AAA
def decode(sequence):
    result = ""
    i = 0
    while (i < len(sequence)):
        if sequence[i].isdigit():
            count = int(sequence[i])
            letter = sequence[i+1]
            result += letter * count
            i += 2
        else:
            result += sequence[i]
            i += 1
    return result


def search(idx, command, args, proteins):
    decoded_sequence = decode(args[0])
    result = f'{idx:03d}  {command}  {decoded_sequence}\n'

    found = False
    matches = []

    for name, data in proteins.items():
        if decoded_sequence in data['sequence']:
            found = True
            matches.append(f'{data['organism']:<25} {name}')

    if found:
        result += f'{"organism":<26}protein\n'
        result += '\n'.join(matches) + '\n'
    else:
        result += 'NOT FOUND\n'

    return result + '----------------------------------------------------------------------------------\n'


def diff(idx, command, args, proteins):
    p1, p2 = args[0], args[1]
    result = f'{idx:03d}  {command}  {p1}  {p2}\n'
    result += 'amino-acids difference:\n'

    missing = []
    if p1 not in proteins: 
        missing.append(p1)
    if p2 not in proteins:
        missing.append(p2)

    if missing:
        result += f'MISSING: {", ".join(missing)}\n'
    else:
        seq1 = proteins[p1]['sequence']
        seq2 = proteins[p2]['sequence']
        diff_count = 0

        for a, b in zip(seq1, seq2):
            if a != b:
                diff_count += 1

        diff_count += abs(len(seq1) - len(seq2))
        result += f"{diff_count}\n"

    return result + '----------------------------------------------------------------------------------\n'


def mode(idx, command, args, proteins):
    p_name = args[0]
    result = f"{idx:03d}  {command}  {p_name}\n"
    result += "amino-acid occurs:\n"

    if p_name not in proteins:
        result += f"MISSING: {p_name}\n"
    else:
        seq = proteins[p_name]['sequence']

    counts = {}
    for letter in seq:
        counts[letter] = counts.get(letter, 0) + 1

    sorted_items = sorted(counts.items(), key=lambda x: (-x[1], x[0]))
    best_letter, max_count = sorted_items[0]

    result += f"{best_letter:<12}{max_count}\n"
    return result + '----------------------------------------------------------------------------------\n'


def main():
    # читаем имена файлов из консоли
    if len(sys.argv) == 3:
        sequences_file = sys.argv[1]
        commands_file = sys.argv[2]
    else:
        print('Not enough arguments')
        return 1

    # читаем данные о белках из файла
    proteins = {}
    with open(sequences_file, 'r', encoding='utf-8') as f:
        for line in f:
            name, organism, sequence = line.strip().split('\t')
            proteins[name] = {
                'organism' : organism,
                'sequence' : sequence
            }

    # читаем из файла и выполняем команды
    with open(commands_file, 'r', encoding='utf-8') as f:
        commands = f.readlines()

    with open('genedata.txt', 'w', encoding='utf-8') as f:
        f.write('Барботко Яна\n')
        f.write('Genetic Searching\n')
        f.write('----------------------------------------------------------------------------------\n')
    
        for idx, line in enumerate(commands, 1):
            parts = line.strip().split('\t')
            command = parts[0]
            args = parts[1:]

            if command == 'search':
                f.write(search(idx, command, args, proteins))
            elif command == 'diff':
                f.write(diff(idx, command, args, proteins))
            elif command == 'mode':
                f.write(mode(idx, command, args, proteins))

main()
