import json
import socket
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


def fetch_profile(login):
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


def print_profile(data):
    print(f"Логин: {data.get('login')}")
    print(f"ID: {data.get('id')}")
    print(f"Имя: {data.get('name')}")


def main():
    print("Выберите источник профиля:")
    print("1 - Сеть (GitHub API)")
    print("2 - Локальный файл (profile_sample.json)")
    choice = input("Ваш выбор: ").strip()

    data = None

    if choice == "1":
        try:
            login = input("Логин GitHub: ")
            data = fetch_profile(login)
            print("\nУспешно получено из сети:")
        except HTTPError as error:
            print(f"Сервер вернул HTTP {error.code}")
        except (URLError, TimeoutError, socket.timeout):
            print("Не удалось получить ответ по сети")
        except (ValueError, UnicodeError) as error:
            print(f"Ошибка данных: {error}")
        except OSError as error:
            print(f"Ошибка доступа: {error}")

    elif choice == "2":
        sample_path = Path(__file__).resolve().parent / "profile_sample.json"
        try:
            with open(sample_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            print("\nИспользованы учебные локальные данные:")
        except FileNotFoundError:
            print("Локальный файл не найден. Убедитесь, что создан profile_sample.json")
        except (ValueError, json.JSONDecodeError) as error:
            print(f"Ошибка данных: {error}")
        except OSError as error:
            print(f"Ошибка доступа: {error}")

    if data:
        print_profile(data)


if __name__ == "__main__":
    main()
