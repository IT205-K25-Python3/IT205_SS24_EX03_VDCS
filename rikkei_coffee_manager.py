import re

class MemberCard:
    point_value_vnd = 1000  # Class Attribute

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        # Kiểm tra mã bắt đầu bằng RC và theo sau là đúng 2 chữ số
        return bool(re.fullmatch(r"RC\d{2}", card_id))

    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value

    def earn_points(self, bill_amount):
        earned = bill_amount // 10000
        self.__points += earned
        if self.__points >= 100:
            self.__tier = "VIP"
        return earned

    def redeem_points(self, points_to_use):
        if points_to_use <= 0 or points_to_use > self.__points:
            return False
        self.__points -= points_to_use
        return points_to_use * self.point_value_vnd

# --- Hệ thống Main ---
cards_database = []

def main():
    while True:
        print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
        print("1. Xem danh sách thẻ thành viên\n2. Đăng ký thẻ mới\n3. Khách mua hàng (Tích điểm)\n"
              "4. Khách dùng điểm (Đổi ưu đãi)\n5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)\n6. Thoát")
        choice = input("Chọn chức năng (1-6): ")

        if choice == '1':
            for card in cards_database:
                print(f"Mã: {card.card_id} | Tên: {card.name:12} | Điểm: {card.points:<4} | Hạng: {card.tier}")
        
        elif choice == '2':
            cid = input("Nhập mã thẻ: ")
            if not MemberCard.is_valid_card_id(cid):
                print("Mã thẻ không đúng định dạng (VD: RC01)!")
                continue
            if any(c.card_id == cid for c in cards_database):
                print("Mã thẻ đã tồn tại trong hệ thống!")
                continue
            name = input("Nhập tên khách hàng: ")
            cards_database.append(MemberCard(cid, name))
            print("Đăng ký thẻ thành công!")

        elif choice == '3':
            cid = input("Nhập mã thẻ: ")
            card = next((c for c in cards_database if c.card_id == cid), None)
            if card:
                amt = int(input("Nhập tổng tiền hóa đơn: "))
                old_tier = card.tier
                earned = card.earn_points(amt)
                print(f"Số điểm được tích: {earned}. Tổng điểm: {card.points}. Hạng: {card.tier}")
                if old_tier == "Standard" and card.tier == "VIP":
                    print("Chúc mừng! Khách hàng đã được nâng hạng lên VIP.")
            else: print("Không tìm thấy thẻ!")

        elif choice == '4':
            cid = input("Nhập mã thẻ: ")
            card = next((c for c in cards_database if c.card_id == cid), None)
            if card:
                pts = int(input("Nhập số điểm muốn sử dụng: "))
                discount = card.redeem_points(pts)
                if discount is False:
                    print("Không thể đổi điểm! Điểm không hợp lệ hoặc vượt quá số dư.")
                else:
                    print(f"Đã trừ {pts} điểm. Giảm giá {discount:,} VNĐ. Điểm còn lại: {card.points}")
            else: print("Không tìm thấy thẻ!")

        elif choice == '5':
            print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            new_val = int(input("Nhập tỷ giá mới cho 1 điểm: "))
            MemberCard.update_point_value(new_val)
            print("Cập nhật thành công!")

        elif choice == '6':
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

if __name__ == "__main__":
    main()