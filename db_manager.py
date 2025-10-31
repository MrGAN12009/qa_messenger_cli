import sqlite3

from models import User, Message, Answer

class DBManager:
    def __init__(self):
        self.path = "messages_qa.db"
        self._init_tables()

    def _init_tables(self):
        with sqlite3.connect(self.path) as conn:
            sql = conn.cursor()

            sql.execute(
                """
                CREATE TABLE IF NOT EXISTS Users(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL
                )
                """
            )

            sql.execute(
                """
                CREATE TABLE IF NOT EXISTS Messages(
                    message_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    sender_username TEXT NOT NULL,
                    taker_username TEXT NOT NULL,
                    message TEXT NOT NULL,
                    answer_to INTEGER,
                    was_checked INTEGER NOT NULL DEFAULT 0,
                    timestamp TEXT
                )
                """
            )


    #User
    def add_user(self,  username: str, password: str) -> None:
        with sqlite3.connect(self.path) as conn:
            sql = conn.cursor()
            sql.execute("""INSERT OR IGNORE INTO Users(username, password) VALUES (?, ?)""",
                        (username, password))

    def get_user(self, username: str) -> User | None:
        with sqlite3.connect(self.path) as conn:
            sql = conn.cursor()
            sql.execute("""SELECT username, password FROM Users WHERE username = ?""",
                        (username, ))
            row = sql.fetchone()
        if row is None:
            return None
        return User(row[0], row[1])

    def set_user_password(self, user: User, password: str) -> None:
        with sqlite3.connect(self.path) as conn:
            sql = conn.cursor()
            sql.execute("""UPDATE Users SET password = ? WHERE username = ? AND password = ?""",
                        (password, user.get_username(), user.get_password()))


    #messages
    def add_message(self, message: Message) -> None:
        with sqlite3.connect(self.path) as conn:
            sql = conn.cursor()
            sql.execute(
                """INSERT INTO Messages(sender_username, taker_username, message, timestamp) VALUES(?, ?, ?, ?)""",
                (
                    message.get_sender(),
                    message.get_recipient(),
                    message.get_message(),
                    str(message.get_timemark()),
                ),
            )

    def add_answer(self, answer: Answer) -> None:
        with sqlite3.connect(self.path) as conn:
            sql = conn.cursor()
            sql.execute(
                """INSERT INTO Messages(sender_username, taker_username, message, answer_to, timestamp)
                       VALUES (?, ?, ?, ?, ?)""",
                (
                    answer.get_sender(),
                    answer.get_recipient(),
                    answer.get_message(),
                    answer.get_answer_to(),
                    str(answer.get_timemark()),
                ),
            )

    def get_message_id(self, message: Message) -> str:
        with sqlite3.connect(self.path) as conn:
            sql = conn.cursor()
            sql.execute(
                "SELECT message_id FROM Messages WHERE sender_username = ? AND taker_username = ? AND timestamp = ?;",
                (message.get_sender(), message.get_recipient(), str(message.get_timemark())),
            )
            ret = sql.fetchone()

        if ret is None:
            raise KeyError
        return ret[0]

    def get_message_text(self, message_id: int, user: User) -> str:
        with sqlite3.connect(self.path) as conn:
            sql = conn.cursor()
            sql.execute("SELECT message, sender_username, message_id FROM Messages WHERE message_id = ? AND (sender_username = ? OR taker_username = ?);",
                        (message_id, user.get_username(), user.get_username()))
            ret = sql.fetchone()

        if ret is None:
            return None

        return ret

    # Получение message как объект
    # def get_message(self, message_id: int, user: User) -> Message | None:
    #     with sqlite3.connect(self.path) as conn:
    #         sql = conn.cursor()
    #         sql.execute("SELECT * FROM Messages WHERE message_id = ? AND (sender_username = ? OR taker_username = ?);",
    #                     (message_id, user.get_username(), user.get_username()))
    #         ret = sql.fetchone()
    #
    #     if ret is None:
    #         return None
    #     ret = ret[0]
    #
    #
    #     return Message()

    def get_new_messages(self, user: User):
        with sqlite3.connect(self.path) as conn:
            sql = conn.cursor()
            sql.execute("""SELECT message_id, sender_username, message FROM Messages WHERE taker_username = ? AND was_checked = 0""",
                        (user.get_username(), ))
            ret = sql.fetchall()
            sql.execute("""UPDATE Messages SET was_checked = 1 WHERE taker_username = ? AND was_checked = 0;""",
                        (user.get_username(),))
        if ret is None:
            raise KeyError

        return ret

    def get_new_messages_count(self, user: User) -> int:
        with sqlite3.connect(self.path) as conn:
            sql = conn.cursor()
            sql.execute("""SELECT COUNT(*)
                        FROM Messages
                        WHERE taker_username = ?
                        AND was_checked = 0""",
                        (user.get_username(),))
            ret = sql.fetchall()
        return ret[0][0]
























