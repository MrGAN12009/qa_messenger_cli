from datetime import datetime


class User:
    def __init__(self,username: str,password: str) -> None:
        self._username = username
        self._password = password

    def get_username(self) -> str:
        return self._username
    def get_password(self) -> str:
        return self._password

    def set_password(self, password) -> None:
        self._password = password


class Message:
    def __init__(self, sender:User, recipient:User, message:str) -> None:
        self._sender = sender
        self._recipient = recipient
        self._message = message
        self._timemark = datetime.now()

    def get_sender(self) -> str:
        return self._sender.get_username()
    def get_recipient(self) -> str:
        return self._recipient.get_username()
    def get_message(self) -> str:
        return self._message
    def get_timemark(self) -> datetime:
        return self._timemark


class Answer(Message):
    def __init__(self, sender:User, recipient:User, message:str, answer_to: id) -> None:
        super().__init__(sender, recipient, message)
        self._answer_to = answer_to

    def get_answer_to(self) -> Message:
        return self._answer_to