import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt

# --- ЗАДАЧА 1: Загрузка данных и общая статистика ---

def load_users_data():
    try:
        tree = ET.parse('users.xml')
        users = []
        for elem in tree.getroot().findall('user'):
            users.append({
                'user_id': int(elem.find('user_id').text),
                'name': elem.find('name').text,
                'age': int(elem.find('age').text),
                'weight': int(elem.find('weight').text),
                'fitness_level': elem.find('fitness_level').text,
                'workouts': []
            })
        return users
    except FileNotFoundError:
        print("Файл users.xml не найден")
        return []

def load_workouts_data():
    try:
        tree = ET.parse('workouts.xml')
        workouts = []
        for elem in tree.getroot().findall('workout'):
            workouts.append({
                'workout_id': int(elem.find('workout_id').text),
                'user_id': int(elem.find('user_id').text),
                'date': elem.find('date').text,
                'type': elem.find('type').text,
                'duration': int(elem.find('duration').text),
                'distance': float(elem.find('distance').text),
                'calories': int(elem.find('calories').text),
                'avg_heart_rate': int(elem.find('avg_heart_rate').text),
                'intensity': elem.find('intensity').text
            })
        return workouts
    except FileNotFoundError:
        print("Файл workouts.xml не найден")
        return []

def get_stats(users, workouts):
    total_workouts = len(workouts)
    total_users = len(users)
    total_calories = sum(w['calories'] for w in workouts)
    total_hours = sum(w['duration'] for w in workouts) / 60
    total_distance = sum(w['distance'] for w in workouts)

    print("ОБЩАЯ СТАТИСТИКА")
    print("===========================")
    print(f"Всего тренировок: {total_workouts}")
    print(f"Всего пользователей: {total_users}")
    print(f"Сожжено калорий: {total_calories}")
    print(f"Общее время: {total_hours:.1f} часов")
    print(f"Пройдено дистанции: {total_distance:.1f} км\n")


# --- ЗАДАЧА 2: Анализ активности и типов тренировок ---

# Обычная функция вместо lambda для сортировки пользователей
def get_workouts_count(user):
    return len(user['workouts'])

def analyze_user_activity(users):
    sorted_users = sorted(users, key=get_workouts_count, reverse=True)

    print("ТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ:")
    for i, u in enumerate(sorted_users[:3], 1):
        count = len(u['workouts'])
        cals = sum(w['calories'] for w in u['workouts'])
        hours = sum(w['duration'] for w in u['workouts']) / 60
        print(f"{i}. {u['name']} ({u['fitness_level']}):")
        print(f"Тренировок: {count}")
        print(f"Калорий: {cals}")
        print(f"Время: {hours:.1f} часов\n")

def analyze_workout_types(workouts):
    total = len(workouts)
    types = {}
    for w in workouts:
        t = w['type']
        if t not in types:
            types[t] = []
        types[t].append(w)

    print("РАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:")
    for t, w_list in types.items():
        count = len(w_list)
        percent = (count / total) * 100
        avg_dur = sum(w['duration'] for w in w_list) / count
        avg_cal = sum(w['calories'] for w in w_list) / count
        print(f"{t.capitalize()}: {count} тренировок ({percent:.1f}%)")
        print(f"Средняя длительность: {round(avg_dur)} мин")
        print(f"Средние калории: {round(avg_cal)} ккал")
    print()

def find_user_workouts(users, user_name):
    for u in users:
        if u['name'].lower() == user_name.lower():
            return u['workouts']
    return []

def analyze_user(user, workouts):
    if not user:
        print("Пользователь не найден")
        return

    user_w = [w for w in workouts if w['user_id'] == user['user_id']]
    count = len(user_w)
    cals = sum(w['calories'] for w in user_w)
    hours = sum(w['duration'] for w in user_w) / 60
    dist = sum(w['distance'] for w in user_w)
    avg_cal = round(cals / count) if count > 0 else 0

    # Ищем самый частый тип тренировки простым циклом
    type_counts = {}
    for w in user_w:
        type_counts[w['type']] = type_counts.get(w['type'], 0) + 1
    
    fav_type = "нет"
    max_count = 0
    for t, c in type_counts.items():
        if c > max_count:
            max_count = c
            fav_type = t

    print(f"ДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ: {user['name']}")
    print("=========================================")
    print(f"Возраст: {user['age']} лет, Вес: {user['weight']} кг")
    print(f"Уровень: {user['fitness_level']}")
    print(f"Тренировок: {count}")
    print(f"Сожжено калорий: {cals}")
    print(f"Общее время: {hours:.1f} часов")
    print(f"Пройдено дистанции: {dist:.1f} км")
    print(f"Средние калории за тренировку: {avg_cal}")
    print(f"Любимый тип тренировки: {fav_type}\n")


# --- ЗАДАЧА 3: Визуализация данных ---

def plot_charts(users, workouts):
    # 1. Круговая диаграмма типов тренировок
    type_counts = {}
    for w in workouts:
        type_counts[w['type']] = type_counts.get(w['type'], 0) + 1

    plt.figure(figsize=(7, 6))
    plt.pie(type_counts.values(), labels=type_counts.keys(), autopct='%1.1f%%')
    plt.title('Распределение типов тренировок')
    plt.show()

    # 2. Столбчатая диаграмма активности пользователей
    sorted_by_count = sorted(users, key=get_workouts_count, reverse=True)
    names = [u['name'] for u in sorted_by_count]
    counts = [len(u['workouts']) for u in sorted_by_count]

    plt.figure(figsize=(9, 5))
    bars = plt.bar(names, counts, color='lightblue')
    plt.title('Активность пользователей (количество тренировок)')
    plt.xlabel('Пользователи')
    plt.ylabel('Количество тренировок')
    plt.xticks(rotation=45)
    plt.bar_label(bars)
    plt.tight_layout()
    plt.show()

    # 3. Столбчатая диаграмма эффективности (калории в минуту)
    type_cals = {}
    type_mins = {}
    for w in workouts:
        t = w['type']
        type_cals[t] = type_cals.get(t, 0) + w['calories']
        type_mins[t] = type_mins.get(t, 0) + w['duration']

    # Ставим эффективность на первое место в списке — Python отсортирует по ней сам!
    eff_list = []
    for t in type_cals:
        eff_val = type_cals[t] / type_mins[t]
        eff_list.append((eff_val, t))

    eff_list.sort(reverse=True)
    t_names = [x[1] for x in eff_list]
    t_vals = [x[0] for x in eff_list]

    plt.figure(figsize=(9, 5))
    bars = plt.bar(t_names, t_vals, color='purple', alpha=0.7)
    plt.title('Эффективность тренировок (калории/минуту)')
    plt.xlabel('Тип тренировки')
    plt.ylabel('Калории в минуту')
    plt.xticks(rotation=45)
    plt.bar_label(bars, fmt='%.2f')
    plt.tight_layout()
    plt.show()

    # 4. Сравнительная диаграмма пользователей по калориям
    # Ставим калории на первое место, чтобы сортировка работала без key и lambda
    user_cals = []
    for u in users:
        c = sum(w['calories'] for w in u['workouts'])
        user_cals.append((c, u['name'], u['fitness_level']))

    user_cals.sort(reverse=True)
    u_vals = [x[0] for x in user_cals]
    u_names = [x[1] for x in user_cals]
    
    color_map = {'продвинутый': 'red', 'средний': 'orange', 'начальный': 'green'}
    u_colors = [color_map.get(x[2], 'gray') for x in user_cals]

    plt.figure(figsize=(10, 5))
    bars = plt.bar(u_names, u_vals, color=u_colors, alpha=0.75)
    plt.title('Сравнение пользователей по общим затраченным калориям')
    plt.xlabel('Пользователи')
    plt.ylabel('Общие калории')
    plt.xticks(rotation=45)
    plt.bar_label(bars, fmt='{:,.0f}')

    for level, color in color_map.items():
        plt.bar(0, 0, color=color, alpha=0.75, label=level.capitalize())
    plt.legend()
    plt.tight_layout()
    plt.show()


# --- ЗАПУСК ПРОГРАММЫ ---

if __name__ == "__main__":
    users = load_users_data()
    workouts = load_workouts_data()

    for u in users:
        u['workouts'] = [w for w in workouts if w['user_id'] == u['user_id']]

    # Задача 1
    get_stats(users, workouts)

    # Задача 2
    analyze_user_activity(users)
    analyze_workout_types(workouts)
    
    # Поиск пользователя обычным циклом
    target_user = None
    for u in users:
        if u['name'].lower() == 'борис':
            target_user = u
            break
    analyze_user(target_user, workouts)

    # Задача 3
    plot_charts(users, workouts)
