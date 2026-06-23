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


class MagicalStance:
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def attack_enemy(self) -> float:
        return 150.0


class Warrior(BaseCharacter):
    def __init__(self, strength: float, **kwargs):
        self.strength = strength
        super().__init__(**kwargs)

    def attack_enemy(self) -> float:
        return self.strength * 2.5


class Spellblade(Warrior, MagicalStance):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def attack_enemy(self) -> float:
        warrior_damage = Warrior.attack_enemy(self)
        magical_damage = MagicalStance.attack_enemy(self)
        return warrior_damage + magical_damage


class VolcanoZone:
    def activate_buff(self, character):
        print("[Duck Typing]: Xác thực môi trường trận đấu thành công!")
        print("[Volcano Zone Effect]: Sức nóng dung nham kích hoạt! Gia tăng +20% sát thương cho Warrior!")


def apply_battleground_effect(environment, character):
    environment.activate_buff(character)

current_hero = None


def handle_create_hero():
    global current_hero
    print("\n--- KHỎI TẠO MA KIẾM SĨ SPELLBLADE ---")
    hp_input = int(input("Nhập lượng máu cơ bản (HP): "))
    strength_input = float(input("Nhập chỉ số sức mạnh (Strength): "))
    
    current_hero = Spellblade(hp=hp_input, strength=strength_input)
    print("\n[Thành công]: Khởi tạo nhân vật Spellblade thành công!")
    
    mro_chain = [cls.__name__ for cls in Spellblade.__mro__]
    print(f"[MRO Architecture]: {' -> '.join(mro_chain)}")
    
    total_hp = current_hero + current_hero
    print(f"[Overloading __add__]: Tổng HP tích lũy khi gộp đội hình: {total_hp}")


def handle_attack():
    _ = (current_hero is None) and print("\n[Thông báo]: Vui lòng chọn chức năng 1 để khởi tạo nhân vật trước.")
    if current_hero is None:
        return

    print("\n--- THI THIẾT KẾ GIAO TRANH & DUCK TYPING ---")
    damage = current_hero.attack_enemy()
    print(f"[Đa hình]: Spellblade vung kiếm ma thuật gây tổng sát thương: {damage} DMG")
    
    volcano_env = VolcanoZone()
    apply_battleground_effect(volcano_env, current_hero)


def main():
    menu_actions = {
        "1": handle_create_hero,
        "2": handle_attack
    }

    while True:
        print("\n====== RPG GAME CORE MENU ======")
        print("1. Khởi tạo Ma kiếm sĩ Spellblade & Xem cấu trúc MRO")
        print("2. Ra lệnh tấn công & Kích hoạt chiến trường (Duck Typing)")
        
        choice = input("Chọn chức năng (1-2): ").strip()

        action = menu_actions.get(choice, lambda: print("[Lỗi]: Chức năng không hợp lệ. Vui lòng chọn lại từ 1 đến 2."))
        
        action()


if __name__ == "__main__":
    main()