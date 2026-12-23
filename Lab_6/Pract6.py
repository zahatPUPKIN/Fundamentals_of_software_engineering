import xml.etree.ElementTree as ET
from collections import Counter
import matplotlib.pyplot as plt

#задача 1:
#load_users_data() возвращает список пользователей, где пользователь — это список параметров этого пользователя
def load_users_data():
    users = []

    
    try:
        users_tree = ET.parse('users.xml')
        for user_elem in users_tree.getroot().findall('user'):
            user = {
                'user_id': int(user_elem.find('user_id').text),
                'name': user_elem.find('name').text,
                'age': int(user_elem.find('age').text),
                'weight': int(user_elem.find('weight').text),
                'fitness_level': user_elem.find('fitness_level').text.strip(),
                'workouts': []
            }

            #добавляем user в список users
            users.append(user)
    #если файла не существует, обрабатываем исключение
    except FileNotFoundError:
        print("Файл users.xml не найден")

    return users

#load_workouts_data() возвращает список тренировок, где тренировка — это список параметров этой тренировки
def load_workouts_data():
    workouts = []

    #пытаемся собрать данные о тренировках
    try:
        workouts_tree = ET.parse('workouts.xml')
        for w_elem in workouts_tree.getroot().findall('workout'):
            #и записываем каждый тег в свой словарь workout
            workout = {
                'workout_id': int(w_elem.find('workout_id').text),
                'user_id': int(w_elem.find('user_id').text),
                'date': w_elem.find('date').text,
                'type': w_elem.find('type').text.strip(),
                'duration': int(w_elem.find('duration').text),
                'distance': float(w_elem.find('distance').text),
                'calories': int(w_elem.find('calories').text),
                'avg_heart_rate': int(w_elem.find('avg_heart_rate').text),
                'intensity': w_elem.find('intensity').text.strip()
            }

            #добавляем workout в список workouts
            workouts.append(workout)
    #если файла не существует, обрабатываем исключение
    except FileNotFoundError:
        print("Файл workouts.xml не найден")

    return workouts

#get_stats(users, workouts) рассчитывает и выводит общую статистику
def get_stats(users, workouts):
    total_workouts = len(workouts)
    total_users = len(users)
    total_calories = sum(w['calories'] for w in workouts)
    total_time_hours = sum(w['duration'] for w in workouts) / 60
    total_distance = sum(w['distance'] for w in workouts)

    print("ОБЩАЯ СТАТИСТИКА")
    print("=" * 27)
    print(f"Всего тренировок: {total_workouts}")
    print(f"Всего пользователей: {total_users}")
    print(f"Сожжено калорий: {total_calories}")
    print(f"Общее время: {total_time_hours:.1f} часов")
    print(f"Пройдено дистанции: {total_distance:.1f} км\n")

#задача 2:
#analyze_user_activity(users) считает общее количество тренировок, калорий, общее время в часах и выводит
#трёх самых активных пользователей
def analyze_user_activity(users):
    #сортируем пользователей по убыванию по количеству тренировок
    sorted_users = sorted(users, key=lambda u: len(u['workouts']), reverse=True)

    print("ТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ:")

    #для каждого пользователя из тройки лучших считаем нужные параметры и выводим
    for i, user in enumerate(sorted_users[:3], start = 1):
        w_count = len(user['workouts'])
        cals = sum(w['calories'] for w in user['workouts'])
        hours = sum(w['duration'] for w in user['workouts']) / 60

        print(f"\t{i}. {user['name']} ({user['fitness_level']}):")
        print(f"\t\tТренировок: {w_count}")
        print(f"\t\tКалорий: {cals}")
        print(f"\t\tВремя: {hours:.1f} часов\n")

#analyze_workout_types(workouts) считает процент, время и количество калорий для каждой тренировки и выводит
#их распределение, как указано в примере
def analyze_workout_types(workouts):
    #общее количество тренировок
    total = len(workouts)
    types_dict = {}

    #группируем тренировки по типу, сохраняя порядок появления
    for workout in workouts:
        #получаем имя типа тренировки
        workout_type = workout['type']

        #если ключа с именем типа нет в словаре типов, инициализируем под этим ключом пустой список
        if workout_type not in types_dict:
            types_dict[workout_type] = []

        #добавляем тренировку в список по ключу
        types_dict[workout_type].append(workout)

    print("РАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:")
    #для каждого типа тренировок в словаре типов тренировок
    for workout_type, workout_list in types_dict.items():
        #считаем процент этого типа среди всех тренировок
        count = len(workout_list)
        percent = (count / total) * 100
        average_duration = round(sum(w['duration'] for w in workout_list) / count)
        average_calories = round(sum(w['calories'] for w in workout_list) / count)

        #выводим
        print(f"\t{workout_type.capitalize()}: {count} тренировок ({percent:.1f}%)")
        print(f"\t\tСредняя длительность: {average_duration} мин")
        print(f"\t\tСредние калории: {average_calories} ккал")

    print()

#find_user_workouts(users, user_name) ищет пользователя по имени и возвращает список его тренировок
def find_user_workouts(users, user_name):
    user = next((u for u in users if u['name'].lower() == user_name.lower()), None)

    if user:
        return user['workouts']

    return []

#analyze_user(user) анализирует пользователя по имени и выводит информацию о нём
def analyze_user(user, workouts):
    if not user:
        print("Пользователь не найден.\n")
        return

    #находим количество тренировок, общее количество калорий, часов, километров и среднее количество калорий
    workouts_count = len(workouts)
    total_calories = sum(w['calories'] for w in workouts)
    total_hours = sum(w['duration'] for w in workouts) / 60
    total_distance = sum(w['distance'] for w in workouts)
    average_calories = round(total_calories / workouts_count) if workouts_count > 0 else 0

    #находим самый частый тип тренировки
    if workouts_count > 0:
        fav_type = Counter(w['type'] for w in workouts).most_common(1)[0][0]
    else:
        fav_type = "нет данных"

    #выводим
    print(f"ДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ: {user['name']}")
    print("=" * (35 + len(user['name'])))
    print(f"Возраст: {user['age']} лет, Вес: {user['weight']} кг")
    print(f"Уровень: {user['fitness_level']}")
    print(f"Тренировок: {workouts_count}")
    print(f"Сожжено калорий: {total_calories}")
    print(f"Общее время: {total_hours:.1f} часов")
    print(f"Пройдено дистанции: {total_distance:.1f} км")
    print(f"Средние калории за тренировку: {average_calories}")
    print(f"Любимый тип тренировки: {fav_type}\n")

#задача 3:
#общая функция для визуализации данных
def visualize_data(users, workouts):
    #круговая диаграмма типов тренировок:
    type_counts = Counter(w['type'] for w in workouts)
    plt.figure(figsize = (8, 6))
    plt.pie(type_counts.values(), labels = type_counts.keys(), autopct = '%1.1f%%', startangle = 90)
    plt.title('Распределение типов тренировок', fontweight = 'bold')
    plt.show()

    #столбчатая диаграмма активности пользователей:
    sorted_by_count = sorted(users, key = lambda u: len(u['workouts']), reverse = True)
    names_act = [u['name'] for u in sorted_by_count]
    counts_act = [len(u['workouts']) for u in sorted_by_count]

    plt.figure(figsize = (10, 5))
    bars = plt.bar(names_act, counts_act, color = 'skyblue')
    plt.title('Активность пользователей (количество тренировок)', fontweight = 'bold')
    plt.xlabel('Пользователи')
    plt.ylabel('Количество тренировок')
    plt.xticks(rotation = 45)
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, yval + 0.15, int(yval), ha = 'center', va = 'bottom', fontsize = 8)
    plt.tight_layout()
    plt.show()

    #столбчатая диаграмма эффективности тренировок (калории/минуту):
    type_stats = {}
    for w in workouts:
        t = w['type']
        if t not in type_stats:
            type_stats[t] = {'cal': 0, 'dur': 0}
        type_stats[t]['cal'] += w['calories']
        type_stats[t]['dur'] += w['duration']

    eff_data = [(t, data['cal'] / data['dur']) for t, data in type_stats.items()]
    eff_data.sort(key = lambda x: x[1], reverse = True)

    eff_types = [x[0] for x in eff_data]
    eff_vals = [x[1] for x in eff_data]

    plt.figure(figsize = (9, 5))
    bars = plt.bar(eff_types, eff_vals, color = 'purple', alpha = 0.75)
    plt.title('Эффективность тренировок (калории/минуту)', fontweight = 'bold')
    plt.xlabel('Тип тренировки')
    plt.ylabel('Калории в минуту')
    plt.xticks(rotation = 45)

    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, yval + 0.1, f"{yval:.2f}", ha = 'center', va = 'bottom', fontsize = 8)

    plt.tight_layout()
    plt.show()

    #сравнительная диаграмма пользователей по общим затраченным калориям:
    user_cals = [(u['name'], sum(w['calories'] for w in u['workouts']), u['fitness_level']) for u in users]
    user_cals.sort(key = lambda x: x[1], reverse = True)

    names_cal = [x[0] for x in user_cals]
    vals_cal = [x[1] for x in user_cals]
    levels = [x[2] for x in user_cals]

    color_map = {'продвинутый': 'red', 'средний': 'orange', 'начальный': 'green'}
    bar_colors = [color_map.get(lvl, 'blue') for lvl in levels]

    plt.figure(figsize = (10, 5))
    bars = plt.bar(names_cal, vals_cal, color = bar_colors, alpha = 0.8)
    plt.title('Сравнение пользователей по общим затраченным калориям', fontweight = 'bold')
    plt.xlabel('Пользователи')
    plt.ylabel('Общие калории')
    plt.xticks(rotation = 45)

    #добавляем значения с разделителем тысяч (как на графике в задании: 4,410)
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, yval + 50, f"{yval:,}", ha = 'center', va = 'bottom', fontsize = 8)

    #легенда по уровням подготовки
    legend_handles = [plt.Rectangle((0, 0), 1, 1, color = color, alpha = 0.8) for color in color_map.values()]
    plt.legend(legend_handles, ['Продвинутый', 'Средний', 'Начальный'])
    plt.tight_layout()
    plt.show()

#основной код работы программы:
#загрузка и связывание данных
users = load_users_data()
workouts = load_workouts_data()

#привязываем тренировки к соответствующим пользователям
for user in users:
    user['workouts'] = [w for w in workouts if w['user_id'] == user['user_id']]

#выполнение задачи 1
get_stats(users, workouts)

#выполнение задачи 2
analyze_user_activity(users)
analyze_workout_types(workouts)
target_name = "Борис"
boris = next((u for u in users if u['name'].lower() == target_name.lower()), None)
boris_workouts = find_user_workouts(users, target_name)
analyze_user(boris, boris_workouts)

#выполнение задачи 3
visualize_data(users, workouts)