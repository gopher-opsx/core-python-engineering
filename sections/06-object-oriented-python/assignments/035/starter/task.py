from abc import ABC, abstractmethod


class Channel(ABC):
    @abstractmethod
    def send(self, text: str) -> str: ...


class Local(Channel):
    def send(self, text: str) -> str:
        return "local " + text


class Notice:
    def __init__(self, channel: Channel) -> None:
        # TODO Remember the channel.
        raise NotImplementedError

    def deliver(self, text: str) -> str:
        # TODO Delegate and return.
        raise NotImplementedError


def solve(text: str) -> str:
    return Notice(Local()).deliver(text)
