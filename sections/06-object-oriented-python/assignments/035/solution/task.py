from abc import ABC, abstractmethod


class Channel(ABC):
    @abstractmethod
    def send(self, text: str) -> str: ...


class Local(Channel):
    def send(self, text: str) -> str:
        return "local " + text


class Notice:
    def __init__(self, channel: Channel) -> None:
        self.channel = channel

    def deliver(self, text: str) -> str:
        return self.channel.send(text)


def solve(text: str) -> str:
    return Notice(Local()).deliver(text)
