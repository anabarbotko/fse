import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
import numpy as np


def load_users_data():
    try:
        users_tree = ET.parse('users.xml')
        users = {}
        for u in users_tree.getroot().findall('user'):
            user_id = int(u.find('user_id').text)
            users[user_id] = {
                'name' : u.find('name').text,
                'age' : int(u.find('age').text),
                'weight' : int(u.find('weight').text),
                'fitness_level' : u.find('fitness_level').text,
                'workouts' : []
            }
        return users
    except FileNotFoundError:
        print('Файл не найден')
        return {}


def load_workouts_data():
    try:
        workouts_tree = ET.parse('workouts.xml')
        workouts = {}
        for w in workouts_tree.getroot().findall('workout'):
            workout_id = int(w.find('workout_id').text)
            workouts[workout_id] = {
                'user_id' : int(w.find('user_id').text),
                'date' : w.find('date').text,
                'type' : w.find('type').text,
                'duration' : int(w.find('duration').text),
                'distance' : float(w.find('distance').text),
                'calories' : int(w.find('calories').text),
                'avg_heart_rate' : int(w.find('avg_heart_rate').text),
                'intensity' : w.find('intensity').text
            }
        return workouts
    except FileNotFoundError:
        print('Файл не найден')
        return {}


def link_workouts_to_users(users, workouts):
    for id, data in workouts.items():
        users[data['user_id']]['workouts'].append(id)


def get_stats(workouts):
    total_calories = 0
    total_duration = 0
    total_distance = 0

    for workout in workouts.values():
        total_calories += workout['calories']
        total_duration += workout['duration']
        total_distance += workout['distance']

    return total_calories, total_duration, total_distance


def print_stats(users, workouts):
    total_calories, total_duration, total_distance = get_stats(workouts)

    print('ОБЩАЯ СТАТИСТИКА')
    print('=' * 50)
    print('Всего тренировок:', len(workouts))
    print('Всего пользователей:', len(users))
    print('Сожжено каллорий:', total_calories)
    print(f'Общее время: {(total_duration / 60):0f} часов')
    print('Пройдено дистанции: ', total_distance)



def analyze_user_activity(users, workouts):
    stats = []
    for data in users.values():
        total_workouts = len(data['workouts'])
        total_calories = 0
        total_duration = 0
        for w in data['workouts']:
            total_calories += workouts[w]['calories']
            total_duration += workouts[w]['duration']

        stats.append((total_workouts, total_calories, total_duration, data['name'], data['fitness_level']))

    user_activity = sorted(stats, reverse=True)
    return user_activity


def print_top_3_users(users, workouts):
    user_activity = analyze_user_activity(users, workouts)

    top_3 = user_activity[:3]
    print('ТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ:')
    place = 1
    for total_workouts, total_calories, total_duration, name, level in top_3:
        print(f'{place}. {name} ({level}):')
        print('Тренировок:', total_workouts)
        print('Калорий:', total_calories)
        print(f'Время: {(total_duration / 60):0f} часов')
        print()
        place += 1


def user_activity_bar_chart(users, workouts):
    user_activity = analyze_user_activity(users, workouts)

    workout_counts = []
    user_names = []
    for data in user_activity:
        workout_counts.append(data[0])
        user_names.append(data[3])

    plt.bar(user_names, workout_counts, color='skyblue', width=0.6)
    plt.title('Активность пользователей (количество тренировок)')
    plt.xlabel('Пользователи')
    plt.ylabel('Количество тренировок')

    plt.show()

    
def analyze_workout_types(workouts):
    # type_to_data[type] = [count, total_duration, total_calories]
    type_to_data = {}

    for data in workouts.values():
        type = data['type']
        type_to_data[type] = type_to_data.get(type, [0, 0, 0])
        type_to_data[type][0] += 1
        type_to_data[type][1] += data['duration']
        type_to_data[type][2] += data['calories']

    return type_to_data


def print_workout_type_stats(workouts):
    type_to_data = analyze_workout_types(workouts)

    print('РАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:')
    for type, data in type_to_data.items():
        print(f'{type}: {data[0]} тренировок ({100 * data[0] / len(workouts)}%)')
        print(f'Средняя длительность: {(data[1] / data[0]):0f} мин')
        print(f'Средние калории: {(data[2] / data[0]):0f} ккал')


def type_efficiency_bar_chart(workouts):
    type_to_data = analyze_workout_types(workouts)

    workout_types = []
    calories_per_minute = []
    for type, data in type_to_data.items():
        workout_types.append(type)
        calories_per_minute.append(data[2] / data[1])

    plt.bar(workout_types, calories_per_minute, color='pink', width=0.6)
    plt.title('Эффективность тренировок (калории/мин)')
    plt.xlabel('Тип тренировки')
    plt.ylabel('Калории в минуту')

    plt.show()


def workout_types_pie_chart(workouts):
    type_to_data = analyze_workout_types(workouts)

    rates = []
    my_labels = []
    types_count = len(type_to_data)
    for type, data in type_to_data.items():
        my_labels.append(type)
        rates.append(100 * data[0] / types_count)

    plt.pie(rates, labels=my_labels, startangle=90)
    plt.show()


def find_user_workouts(users, user_name, workouts):
    for id, data in users.items():
        if data['name'] == user_name:
            user_id = id
            break

    print(f'{user_name}:')
    for workout_id in users[user_id]['workouts']:
        data = workouts[workout_id]
        print(f'Дата: {data["date"]}')
        print(f'Тип: {data["type"]}')
        print(f'Длительность: {data["duration"]}  мин')
        print(f'Дистанция: {data["distance"]} км')
        print(f'Калории: {data["calories"]}')
        print(f'Средний пульс: {data["avg_heart_rate"]}')
        print(f'Интенсивность: {data["intensity"]}')
        print()


def analyze_user(users, user_name, workouts):
    for id, data in users.items():
            if data['name'] == user_name:
                user_id = id
                break

    total_calories = 0
    total_duration = 0
    total_distance = 0
    workout_types = []
    workout_ids = users[user_id]['workouts']
    for workout_id in workout_ids:
        total_calories += workouts[workout_id]['calories']
        total_duration += workouts[workout_id]['duration']
        total_distance += workouts[workout_id]['distance']
        workout_types.append(workouts[workout_id]['type'])

    workout_type_to_frequency = {}
    for type in workout_types:
        workout_type_to_frequency[type] = workout_type_to_frequency.get(type, 0) + 1
    favorite_type = sorted([ (v, k) for k, v in workout_type_to_frequency.items()], reverse=True)[:1]

    results = {
        'name' : user_name,
        'weight' : users[user_id]['weight'],
        'activity_level' : users[user_id]["fitness_level"],
        'workout_count' : len(workout_ids),
        'favorite_workout' : favorite_type,
        'age' : users[user_id]["age"],
        'total_calories' : total_calories,
        'total_duration' : total_duration,
        'total_distance' : total_distance
    }
    return results


def print_user_statistics(users, user_name, workouts):
    res = analyze_user(users, user_name, workouts)

    print(f'ДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ: {user_name}')
    print('=' * 50)
    print(f'Возраст: {res["age"]} лет, Вес: {res["weight"]} кг')
    print(f'Уровень: {res["activity_level"]}')
    print(f'Тренировок: {res["workout_count"]}')
    print(f'Сожжено калорий: {res["total_calories"]}')
    print(f'Общее время: {(res["total_duration"] / 60):1f} часов')
    print(f'Пройдено дистанции: {res["total_distance"]}')
    print(f'Средние калории за тренировку: {(res["total_calories"] / res["workout_count"]):0f}')
    print(f'Любимый тип тренировки: {res["favorite_workout"][0][1]}')


def user_to_calories_bar_chart(users, workouts):
    stats = []

    for data in users.values():
        res = analyze_user(users, data['name'], workouts)
        stats.append((res['total_calories'], res['name'], res['activity_level']))

    res = sorted(stats, reverse=True)

    calories = []
    names = []
    activity_levels = []
    for total_calories, name, level in res:
        calories.append(total_calories)
        names.append(name)
        activity_levels.append(level)

    palette = {'начальный': 'skyblue', 'средний': 'gold', 'продвинутый': 'salmon'}
    colors = [palette[l] for l in activity_levels]

    plt.title('Сравнение пользователей по общим затраченным калориям')
    plt.xlabel('Пользователи')
    plt.ylabel('Общие калории')
    plt.bar(names, calories, color=colors)
    plt.show()


def print_instructions():
    print('Вывести общую статистику - 1')
    print('Вывести топ-3 активных пользователя - 2')
    print('Вывести диаграмму активности пользователей (количество тренировок) - 3')
    print('Вывести статистику по типам тренирвок - 4')
    print('Вывести диаграмму эффективности тренировок (калории в минуту) - 5')
    print('Вывести диаграмму распределения типов тренировок - 6')
    print('Вывести данные всех тренировок пользователя - 7')
    print('Вывести статистику пользователя - 8')
    print('Вывести сравнительную диаграмму пользовтелей по сожженным калориям - 9')
    print('Выход - q')

def main():
    users = load_users_data()
    workouts = load_workouts_data()
    link_workouts_to_users(users, workouts)

    functions = {
        1 : print_stats,
        2 : print_top_3_users,
        3 : user_activity_bar_chart,
        4 : print_workout_type_stats,
        5 : type_efficiency_bar_chart,
        6 : workout_types_pie_chart,
        7 : find_user_workouts,
        8 : print_user_statistics,
        9 : user_to_calories_bar_chart
    }

    while True:
        print_instructions()
        action = input('> ')
        if action.lower() == 'q':
            return 0

        try:
            action = int(action)
        except ValueError:
            print('Введен неверный ключ действия')
            continue

        print()
        if action in [1, 2, 3, 9]:
            functions[action](users, workouts)
        elif action in [4, 5, 6]:
            functions[action](workouts)
        elif action in [7, 8]:
            name = input('Введите имя пользователя: ')
            functions[action](users, name, workouts)
        else:
            print('Введен неверный ключ действия')
        print()


main()