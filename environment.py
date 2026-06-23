class VolcanoZone:
    def activate_buff(self, character):
        print("[Duck Typing]: Xác thực môi trường trận đấu thành công!")
        print("[Volcano Zone Effect]: Sức nóng dung nham kích hoạt! Gia tăng +20% sát thương cho Warrior!")


def apply_battleground_effect(environment, character):
    environment.activate_buff(character)