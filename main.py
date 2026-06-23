from spellblade import Spellblade
from environment import VolcanoZone, apply_battleground_effect

current_hero = None

def handle_create_hero():
    global current_hero
    print("\n--- KHOI TAO MA KIEM SI SPELLBLADE ---")
    hp_input = int(input("Nhap so luong (HP):"))
    strength_input = float(input("Nhap chi so suc manh(Strength): "))

    current_hero = Spellblade(hp=hp_input, strength=strength_input)
    print("\n [Thanh cong]:Khoi tao nhan vat Spellblade thanh cong!")

    mro_chain = [cls.__name__ for cls in Spellblade.__mro__]
    print(f"[MRO Architecture]: {'-->'.join(mro_chain)}")

    total_hp = current_hero + current_hero
    print(f"[Overloading __add__]: Tổng HP tích lũy khi gộp đội hình: {total_hp}")


def handle_attack():
    if current_hero is None: 
        print("\n[Thông báo]: Vui lòng chọn chức năng 1 để khởi tạo nhân vật trước.")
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