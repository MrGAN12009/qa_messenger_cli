import sqlite3
from multiprocessing.connection import answer_challenge
from tkinter import Menu

from pyexpat.errors import messages

from models import *
from db_manager import DBManager
from utils import Validator


def user_auth(db: DBManager) -> User:
    print("Приветствую в системе сообщений GH.\n")
    username = input("Введи логин: ")
    password = input("Введи пароль: ")

    existing = db.get_user(username)
    if existing is None:
        # Создаем нового пользователя
        try:
            db.add_user(username, password)
        except sqlite3.Error as error:
            print(f"Ошибка auth блока - {error}")
        return db.get_user(username)
    # Пользователь существует — проверяем пароль
    if existing.get_password() != password:
        print("Неверный пароль.")
        raise SystemExit(1)
    return existing


def menu(db: DBManager, user: User) -> None:
    print(f"Выберите действие: \n1 - Прочтитать сообщение по ID\n2 - Отправить сообщение\n3 - Просмотреть все новые сообщения")
    choice = input("Ваш выбор: ")
    if choice == "1":
        id = input("Введите ID сообщения: ")
        msg = db.get_message_text(int(id), user)
        if msg is None or len(msg) == 0:
            print("Вы ввели неправильный ID сообщения, или у вас нет доступа к этому сообщению!\n")
            return None
        print(f"Текст сообщения номер {id}:\n{'-'*50}\n{msg[0]}\n{'-'*50}")
        choice2 = input("Вы хотите ответить на сообщение(0 - нет, 1 - да):")
        if choice2 == "0":
            return None
        msg_text = input("Введите сообщение: ")
        user_to = User(msg[1], "password")

        answer = Answer(user, user_to, msg_text, msg[2])
        db.add_answer(answer)

        print("Ответ отправлен!")

        return None
    elif choice == "2":
        username = input("Введите username сообщения: ")
        msg_text = input("Введите сообщение: ")

        user_to = User(username, "password")
        msg = Message(user, user_to, msg_text)

        db.add_message(msg)
        print("Успешно отправлено!")
        return None
    elif choice == "3":
        print("--- новые ссобщения ---")
        messages = db.get_new_messages(user)
        if len(messages) == 0:
            print("Вы просмотрели все новые сообщения!")
        for message in messages:
            print('-'*50)
            print(f"Сообщение номер #{message[0]}")
            print('-'*50)
            print(f"От: {message[1]}")
            print('-'*50)
            print(message[2])
            print('-'*50)
            print("\n")



def main():
    db = DBManager()
    user = user_auth(db)
    print(f"Вы авторизовались в системе, {user.get_username()}!\nРады вас видеть!")
    print(f"{'-'*50}\nЗа время вашего отсутствия вам пришло: {db.get_new_messages_count(user)} новых сообщений\n{'-'*50}")

    while True:
        menu(db, user)




if __name__ == '__main__':
    main()