import json
import socket
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


def fetch_profile(login):
    """Получить профиль GitHub по логину без сторонних библиотек."""
    if not login.strip():
        raise ValueError("Логин не должен быть пустым")

    url = "https://api.github.com/users/" + quote(login.strip(), safe="")
    request = Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "python-course-lab11",
    })

    with urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    if not isinstance(data, dict) or not isinstance(data.get("login"), str):
        raise ValueError("Ответ не похож на профиль пользователя")

    return data


def load_local_profile(path):
    """Прочитать учебный локальный пример профиля."""
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict) or not isinstance(data.get("login"), str):
        raise ValueError("Локальный файл не содержит корректный профиль")

    return data


def display_profile(data):
    """Общая функция вывода профиля для сетевого и локального источника."""
    print("Логин:", data["login"])
    print("ID:", data.get("id"))
    print("Имя:", data.get("name"))


def main():
    folder = Path(__file__).resolve().parent
    print("1 — получить профиль через HTTP")
    print("2 — прочитать локальный учебный пример")
    choice = input("Выберите источник (1 или 2): ").strip()

    try:
        if choice == "1":
            data = fetch_profile(input("Логин GitHub: "))
        elif choice == "2":
            data = load_local_profile(folder / "profile_sample.json")
        else:
            print("Неизвестный пункт меню")
            return

        output_path = folder / "profile.json"
        with open(output_path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
            file.write("\n")

        display_profile(data)
        print("Профиль сохранён в profile.json")

    except HTTPError as error:
        print(f"Сервер вернул HTTP {error.code}")
    except (URLError, TimeoutError, socket.timeout):
        print("Не удалось получить ответ по сети")
    except json.JSONDecodeError as error:
        print(f"Ошибка JSON: {error}")
    except (ValueError, UnicodeError) as error:
        print(f"Ошибка данных: {error}")
    except OSError as error:
        print(f"Ошибка доступа: {error}")


if __name__ == "__main__":
    main()
