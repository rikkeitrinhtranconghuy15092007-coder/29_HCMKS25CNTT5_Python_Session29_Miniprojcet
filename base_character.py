from abc import ABC, abstractmethod

class BaseCharacter(ABC):
    def __init__(self, hp: int, **kwargs):
        self.__base_hp = hp
        super().__init__(**kwargs)

    @property
    def base_hp(self) -> int:
        return self.__base_hp

    @abstractmethod
    def attack_enemy(self):
        pass

    def __add__(self, other):
        if isinstance(other, BaseCharacter):
            return int(self.base_hp + other.base_hp)
        return NotImplemented