from warrior import Warrior
from magical_stance import MagicalStance

class Spellblade(Warrior, MagicalStance):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def attack_enemy(self) -> float:
        warrior_damage = Warrior.attack_enemy(self)
        magical_damage = MagicalStance.attack_enemy(self)
        return warrior_damage + magical_damage