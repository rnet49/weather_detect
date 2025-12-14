import pandas as pd
from datetime import datetime
from weather import get_weather_by_city, get_weather_by_coords
from location import get_current_location
from database import init_db, save_history, get_last_requests


def print_weather(city, data):
    now = datetime.now().strftime("%d.%m.%Y %H:%M")

    print(f"\n🕒 Время запроса: {now}")
    print(f"📍 Город: {city}")
    print(f"☁ Погода: {data['description'].capitalize()}")
    print(f"🌡 Температура: {data['temperature']:.1f} °C")
    print(f"💨 Ветер: {data['wind_speed']:.1f} м/с")

def print_history_pandas(rows):
    if not rows:
        print("\nИстория запросов пуста")
        return

    # Превращаем строки из SQLite в список словарей
    data = []
    for row in rows:
        # row = (id, time, city, description, temperature, wind_speed)
        data.append({
            "ID": row[0],
            "Время": datetime.strptime(row[1], "%Y-%m-%d %H:%M:%S").strftime("%d.%m.%Y %H:%M"),
            "Город": row[2],
            "Погода": row[3].capitalize(),
            "Температура": round(row[4], 1),
            "Ветер": round(row[5], 1)
        })

    df = pd.DataFrame(data)
    # Красивый вывод с выравниванием по центру
    print("\n" + df.to_string(index=False, justify='center'))


def menu():
    print("\n1 — Погода по названию города")
    print("2 — Погода по текущему местоположению")
    print("3 — Показать последние N запросов")
    print("4 — Выход")


def main():
    init_db()

    while True:
        menu()
        choice = input("Выберите пункт меню: ")

        if not choice.isdigit():
            print("Меню работает только с цифрами")
            continue

        if choice == "1":
            city = input("Введите название города: ")
            try:
                data = get_weather_by_city(city)
                print_weather(city, data)
                save_history(city, data)
            except Exception as e:
                print(e)

        elif choice == "2":
            try:
                city, lat, lon = get_current_location()
                data = get_weather_by_coords(lat, lon)
                print_weather(city, data)
                save_history(city, data)
            except Exception as e:
                print(e)

        elif choice == "3":
            n = input("Сколько последних запросов показать? ")
            if n.isdigit():
                rows = get_last_requests(int(n))
                print_history_pandas(rows)
            else:
                print("Введите число")

        elif choice == "4":
            print("Выход...")
            break

        else:
            print("Неверный пункт меню")


if __name__ == "__main__":
    main()
