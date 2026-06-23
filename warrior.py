from base_character import BaseCharacter

class Warrior(BaseCharacter):
    def __init__(self, strength: float, **kwargs):
        self.strength = strength
        super().__init__(**kwargs)

    def attack_enemy(self) -> float:
        return self.strength * 2.5