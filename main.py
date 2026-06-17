# Phần 1. Phân tích
# 1. Thuộc tính lớp: service_charge (phụ phí), để chung cho cả class vì quán áp dụng phụ phí cho toàn bộ thực đơn, không phải rải rác từng món.
# 2. Thuộc tính đối tượng: item_id, item_name để public vì mã và tên món thì công khai. __base_price và __is_available phải để private (có 2 dấu gạch dưới) để chống thu ngân hoặc người khác sửa đè dữ liệu.
# 3. Phương thức:
# - __init__: Khởi tạo mã, tên, giá gốc. Trạng thái __is_available mặc định gán là True (còn hàng).
# - Getters/Setters: Cần @property cho base_price và is_available để vòng lặp bên ngoài đọc được dữ liệu in ra màn hình. Thêm .setter cho base_price để tạo bộ lọc chặn giá trị âm.
# - Phương thức đối tượng: toggle_availability (đảo True/False) và calculate_selling_price (giá gốc + giá gốc * phụ phí). Nhận tham số self.
# - Phương thức lớp: update_service_charge dùng @classmethod và tham số cls để đổi biến phụ phí chung của cả hệ thống.
# - Phương thức tĩnh: is_valid_item_id dùng @staticmethod, nhận tham số chuỗi để check độ dài bằng 4, 2 ký tự đầu là chữ hoa, 2 ký tự sau là số.


# Phần 2. code
class MenuItem:
    service_charge = 0.0
    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name.title()
        self.__base_price = base_price
        self.__is_available = True
    @property
    def base_price(self):
        return self.__base_price
    @base_price.setter
    def base_price(self, new_price):
        if new_price > 0:
            self.__base_price = new_price
        else:
            print("Giá đồ uống phải lớn hơn 0! Giá cũ được giữ nguyên.")

    @property
    def is_available(self):
        return self.__is_available
    def toggle_availability(self):
        self.__is_available = not self.__is_available
    def calculate_selling_price(self):
        return self.__base_price + (self.__base_price * MenuItem.service_charge)
    @classmethod
    def update_service_charge(cls, new_rate):
        cls.service_charge = new_rate

    @staticmethod
    def is_valid_item_id(item_code):
        if len(item_code) == 4 and item_code[:2].isupper() and item_code[:2].isalpha() and item_code[2:].isdigit():
            return True
        return False

menu_db = [
    MenuItem("CF01", "Cà Phê Đen", 30000),
    MenuItem("CF02", "Bạc Xỉu", 45000),
    MenuItem("TE01", "Trà Đào Cam Sả", 50000)
]

while True:
    print("===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
    print("1. Xem thực đơn & Giá niêm yết")
    print("2. Thêm món mới vào menu")
    print("3. Cập nhật trạng thái (Hết hàng/Còn hàng)")
    print("4. Điều chỉnh giá gốc của món")
    print("5. Cập nhật phụ phí dịch vụ toàn hệ thống")
    print("6. Thoát chương trình")
    print("======================================================")

    try:
        chon = int(input("Chọn chức năng (1-6): "))
    except ValueError:
        continue

    if chon == 1:
        print("--- THỰC ĐƠN RIKKEI COFFEE ---")
        for i, item in enumerate(menu_db, 1):
            trang_thai = "Đang bán" if item.is_available else "HẾT HÀNG"
            gia_niem_yet = int(item.calculate_selling_price())
            print(f"{i}. Mã: {item.item_id} | Tên: {item.item_name} | Trạng thái: {trang_thai} | Giá niêm yết: {gia_niem_yet:,} VNĐ")

    elif chon == 2:
        print("--- THÊM MÓN MỚI VÀO MENU ---")
        ma_mon = input("Nhập mã món: ")
        if not MenuItem.is_valid_item_id(ma_mon):
            print("Mã món không hợp lệ! Mã món phải gồm 2 chữ cái in hoa và 2 chữ số. Ví dụ: CF01.")
        else:
            trung_ma = False
            for item in menu_db:
                if item.item_id == ma_mon:
                    trung_ma = True
                    break
            if trung_ma:
                print("Mã món đã tồn tại trong hệ thống!")
            else:
                ten_mon = input("Nhập tên món: ")
                gia_goc = int(input("Nhập giá gốc: "))
                mon_moi = MenuItem(ma_mon, ten_mon, gia_goc)
                menu_db.append(mon_moi)
                print("Thêm món mới thành công!")

    elif chon == 3:
        print("--- CẬP NHẬT TRẠNG THÁI MÓN ---")
        ma_mon = input("Nhập mã món cần cập nhật: ")
        tim_thay = None
        for item in menu_db:
            if item.item_id == ma_mon:
                tim_thay = item
                break
        if tim_thay:
            tim_thay.toggle_availability()
            chuoi_trang_thai = "ĐANG BÁN" if tim_thay.is_available else "HẾT HÀNG"
            print(f"Đã cập nhật {tim_thay.item_name} thành {chuoi_trang_thai}!")
        else:
            print("Không tìm thấy mã món!")

    elif chon == 4:
        print("--- ĐIỀU CHỈNH GIÁ GỐC CỦA MÓN ---")
        ma_mon = input("Nhập mã món cần đổi giá: ")
        tim_thay = None
        for item in menu_db:
            if item.item_id == ma_mon:
                tim_thay = item
                break
        if tim_thay:
            gia_moi = int(input("Nhập giá tiền mới: "))
            if gia_moi > 0:
                tim_thay.base_price = gia_moi
                print("Cập nhật giá gốc thành công!")
            else:
                tim_thay.base_price = gia_moi
        else:
            print("Không tìm thấy mã món!")
    elif chon == 5:
        print("---CẬP NHẬT PHỤ PHÍ DỊCH VỤ TOÀN HỆ THỐNG ---")
        print(f"Phụ phí hiện tại: {MenuItem.service_charge * 100:.0f}%")
        phu_phi_moi = float(input("Nhập phụ phí mới. Ví dụ 0.1 tương ứng 10%: "))
        MenuItem.update_service_charge(phu_phi_moi)
        print("Cập nhật phụ phí dịch vụ thành công!")

    elif chon == 6:
        print("Cảm ơn bạn đã sử dụng hệ thống Rikkei Coffee!")
        break