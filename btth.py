class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5
    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []
    @property
    def password(self):
        return "********"
    @password.setter
    def password(self, new_password):
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password
    @property
    def plan(self):
        return self.__plan
    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email
    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit
    def add_profile(self, profile_name):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return
        self.profiles.append(profile_name)
        print("Đã thêm Profile thành công!")
    def upgrade_plan(self, new_plan):
        plans = ["Basic", "Standard", "Premium"]
        if new_plan in plans:
            self.__plan = new_plan
            print("Cập nhật gói cước thành công!")
        else:
            print("Gói cước không hợp lệ!")
    def display_info(self):
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print("Email:", self.email)
        print("Mật khẩu:", self.password)
        print("Gói cước:", self.plan)
        print("Profiles:", self.profiles)
current_account = None
while True:
    choice = input("""
===== NETFLIX ACCOUNT MANAGER =====
1. Đăng ký tài khoản mới
2. Xem thông tin tài khoản
3. Thêm người xem
4. Nâng cấp gói cước
5. Cập nhật chính sách Netflix
6. Thoát chương trình
===================================
Chọn chức năng (1-6): 
""")
    match choice:
        case "1":
            email = input("Nhập Email: ").strip()
            if not NetflixAccount.validate_email(email):
                print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
            else:
                account = NetflixAccount(email)
                while True:
                    try:
                        password = input("Nhập mật khẩu: ")
                        account.password = password
                        current_account = account
                        print("Đăng ký tài khoản thành công!")
                        break
                    except ValueError as e:
                        print(e)
        case "2":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            else:
                current_account.display_info()
        case "3":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            else:
                profile_name = input("Nhập tên Profile: ")
                current_account.add_profile(profile_name)
        case "4":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            else:
                print("""
Các gói cước:
1. Basic
2. Standard
3. Premium
""")
                plan = input("Nhập tên gói: ").strip()
                current_account.upgrade_plan(plan)
        case "5":
            try:
                new_limit = int(input("Nhập số lượng Profile tối đa mới: "))
                NetflixAccount.update_max_profiles(new_limit)
                print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {new_limit}")
            except ValueError:
                print("Vui lòng nhập số hợp lệ!")
        case "6":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")