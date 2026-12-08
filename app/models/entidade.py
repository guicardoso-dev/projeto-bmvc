from abc import ABC, abstractmethod


class Entidade(ABC):

    def __init__(self, id):
        self.__id = int(id)

    @property
    def id(self):
        return self.__id

    @abstractmethod
    def to_dict(self):
        pass
