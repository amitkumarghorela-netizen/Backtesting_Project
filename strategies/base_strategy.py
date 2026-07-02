from abc import ABC, abstractmethod


class BaseStrategy(ABC):

    def __init__(self, portfolio):
        self.portfolio = portfolio

    @abstractmethod
    def execute(self, data):
        pass