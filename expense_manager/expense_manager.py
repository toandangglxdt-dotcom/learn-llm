
import csv
import os
import re
from datetime import datetime


class Expense:
    def __init__(self, date, amount, category, note):
        self.date       = date
        self.amount     = int(amount) # Để class trả về int thay vì text
        self.category   = category
        self.note       = note

    def show_info(self):
        print(f'{self.date} | {self.amount} | {self.category} | {self.note}')

    def to_list(self):
        return [self.date, self.amount, self.category, self.note]
    

# Hàm lưu dữ liệu sau khi đã xữ lý từ list vào file
def save_expenses(expenses, file_name):
    with open(file = file_name, mode = 'w', newline = "", encoding = 'utf-8') as f_expense:
        writer = csv.writer(f_expense)

        # Chưa tồn tại file thì tạo tiêu đề --> Chỉ dùng với mode 'a'
        # if is_existed_f_expenses is False:

        # mode 'w' xóa nội dung và tải lại nên xóa luôn tiêu đề sau lần chạy 1 --> luôn tạo lại tiêu đề
        writer.writerow(['date', 'amount', 'category', 'note'])

        # Duyệt khoản chi, mỗi dòng ghi bằng to_list()
        for expense in expenses:
            writer.writerow(expense.to_list())


# Hàm tải dữ liệu từ file vào list
def load_expenses(file_name):
    # Kiểm tra file tồn tại, nếu không tồn tại trả về list rỗng
    file_existed = os.path.exists(file_name)

    if file_existed is False:
        return []

    list_expense = []

    # Đọc file, truyền từng dòng vào list
    with open(file = file_name, encoding = 'utf-8') as f:
        reader = csv.reader(f)

        # Loại bỏ dòng đầu (tiêu đề)
        next(reader)

        for row in reader:
            # reader trả về 1 dòng = 1 list
            expense = Expense(row[0], row[1], row[2], row[3])
            list_expense.append(expense)

    return list_expense


# [Chức năng 4] Hàm summary dữ liệu theo category
def category_summary(expenses):
    dict_category = {}

    for expense in expenses:
        if expense.category in dict_category:
            dict_category[expense.category] += expense.amount
        else:
            dict_category.update({expense.category : expense.amount})

    return dict_category


# [Chức năng 1] Hàm ràng giá trị chọn danh mục 
def choose_category():
    list_cat = ['Thiết yếu', 'Ăn chơi', 'Dài hạn', 'Học tập', 'Cho đi', 'Đầu tư']

    print()
    print('Danh mục:')
    for i in range(len(list_cat)):
        print(i + 1, end = '. ')
        print(list_cat[i])
    print()

    while True:
        try:
            print()
            category_choice = int(input(f'Chọn danh mục (1-{len(list_cat)}): '))

            if category_choice not in range(1, len(list_cat) + 1):
                print()
                print(r'Vui lòng nhập số theo danh mục muốn chọn')
            else:
                break
        except ValueError:
            print()
            print(r'Vui lòng nhập số theo danh mục muốn chọn')

    idx = category_choice - 1
    return list_cat[idx]


# [Chức năng 1] nhập số tiền giao dịch
def inp_amount():
    while True:
        try:
            print()
            amount = int(input("+ Số tiền: "))
            break
        except ValueError:
            print(r'Vui lòng nhập đúng số tiền, ví dụ: 200000')

    return amount

# [Chức năng 1] nhập ngày giao dịch
def inp_date():
    while True:
        try:
            print()

            #Chuẩn hóa trước khi so sánh
            date = input("+ Ngày giao dịch: ")

            ## Chuyển dấu .- thành /
            date = re.sub(r'[.-]', r'/', date)

            ## Xóa khoảng trắng (cách, tab, xuống dòng, ...)
            date = re.sub(r'\s', '', date)

            # kiểm tra giá trị sau khi chuẩn hóa
            # Chỉ gọi để kiểm tra, không gán giá trị (giữ date = d/m/Y thay vì Y-m-d)
            datetime.strptime(date, r'%d/%m/%Y')
            break
        
        except ValueError:
            print()
            print(r'Vui lòng nhập theo định dạng "ngày/tháng/năm" ví dụ: 16/11/1997')

    return date

# Đường dẫn file chưa chi tiêu thư mục tuần 8
f_path_expenses = r"D:\DangNguyenKhanhToan\learn\llm\week_8\expense_manager\expenses.csv"

# Trả về một list chứa các object của Class "Expense" --> chỉ có thể show_info để xem, vì print không biết hiển thị như thế nào
expenses = load_expenses(f_path_expenses)


while True:
    # in menu chính
    print("\n=== QUẢN LÝ CHI TIÊU ===")
    print("1. Thêm khoản chi")
    print("2. Xóa khoản chi")
    print("3. Xem chi tiết giao dịch")
    print("4. Xem báo cáo tổng quan")
    print("--")
    print('0. Thoát')

    # Kiểm tra giá trị người dùng nhập
    val_err_warn = "Vui lòng nhận số theo nội dung muốn thực hiện!"

    try:
        user_inp = int(input("\nNhập lựa chọn: "))
        if user_inp not in range(0, 5):
            print("\n", val_err_warn)
    except ValueError:
        print("\n", val_err_warn)
        continue


    # Thực hiện tác vụ người dùng chọn
    # Thoát
    if user_inp == 0:
        break


    # Thêm giao dịch
    elif user_inp == 1:
        print("\nVui lòng điền đầy đủ thông tin sau: ")

        # Nhập ngày
        date = inp_date()

        # Nhập số tiền
        amount = inp_amount()

        # Nhập danh mục
        category = choose_category()

        # Nhập ghi chú
        note = input("+ Ghi chú: ")

        expense = Expense(date, amount , category, note)
        expenses.append(expense)
        save_expenses(expenses = expenses, file_name = f_path_expenses)


    # Xóa giao dịch
    elif user_inp == 2:
        # expense là list không phải file nên không có tiêu đề
        if len(expenses) == 0:
            print('\nChưa có khoản chi nào, vui lòng chọn chức năng khác.')
            continue

        print()
        # In giao dịch kèm số thứ tự
        for i in range(len(expenses)):
            # print mặc định end = '\n', thay bằng '. ' để in stt trước giao dịch
            print(i + 1, end = '. ')
            expenses[i].show_info()

        print("--\n Nhấn 0 để trở lại menu")

        # Người dùng nhập số thứ tự, nếu sai thì yêu cầu nhập lại đến khi đúng
        while True:
            try:
                inp_del_idx = int(input("\nNhập số thứ tự cần xóa: "))

                # Số nhập phải trong phạm vi stt giao dịch hiện có, bao gồm số 0 để thoát và trở lại menu
                if inp_del_idx in range(len(expenses) + 1):
                    break
                else:
                    print(f'\nVui lòng nhập số từ 1 .. {len(expenses)}')
                    # Không cần continue vì kết vòng lặp
            except ValueError:
                print(f'\nVui lòng nhập số từ 1 .. {len(expenses)}')
                # Không cần continue vì kết vòng lặp

        if inp_del_idx == 0:
            # Trở lại menu
            continue
        else:
            # i - 1 để đúng index list
            del_val = expenses.pop(inp_del_idx - 1)
            print(f'\nĐã xóa: {inp_del_idx}', end = '. ')
            del_val.show_info()
            save_expenses(expenses = expenses, file_name = f_path_expenses)


    # Xem chi tiết
    elif user_inp == 3:
        print()
        print('==== CHI TIẾT GIAO DỊCH =====')
        print('Ngày giao dịch | Số tiền | Danh mục | Ghi chú')
        for expense in expenses:
            expense.show_info()


    # Báo cáo tổng quan
    elif user_inp == 4:

        # Thông báo nếu không có khoản chi
        # expense là list không phải file nên không có tiêu đề
        if len(expenses) == 0:
            print('\nChưa có khoản chi nào, vui lòng chọn chức năng khác.')
            continue

        # Tính tổng
        total_amount = 0
        for expense in expenses:
            total_amount += expense.amount

        # Tính tổng theo danh mục
        cat_summ = category_summary(expenses = expenses)

        # Báo cáo
        print('\n===== BÁO CÁO TỔNG QUAN =====')
        print(f'Tổng chi: {total_amount}')
        print(f'Số khoản chi: {len(expenses)}')
        print('Theo danh mục:')
        for cat in cat_summ:
            print(f'- {cat}: {cat_summ[cat]}')
        
        