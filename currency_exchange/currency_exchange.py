



import requests

https_test_0 = 'https://api.github.com'

https_test_1 = 'https://week_6_test_https.com'

https_test_2 = 'https://api.github.com/khong-ton-tai'

menu_from = '''
Đổi từ

    1. USD (Đô-La Mỹ)
    2. EUR (Ơ-Rô)
    3. VNĐ (Việt Nam Đồng)
'''

menu_to = '''
Đổi thành

    1. USD (Đô-La Mỹ)
    2. EUR (Ơ-Rô)
    3. VNĐ (Việt Nam Đồng)
'''

from_inp = 0
exchange_from = ''

to_inp = 0
exchange_to = ''

amount = 0

def get_user_inp(menu, inp):
    exchange = ''
    
    while inp not in range(1,4):    
        print(menu)

        try:
            inp = int(input('Nhập số thứ tự đơn vị: '))

            # Dùng để thoát khi test code
            if inp == 0:
                break
            elif inp == 1:
                exchange = 'usd'
            elif inp == 2:
                exchange = 'eur'
            elif inp == 3:
                exchange = 'vnd'
            else:
                print('Nhập đúng số trong menu!')

        except ValueError:
            print('Nhập đúng số trong menu!')

    return exchange

while True:

    exchange_from = get_user_inp(menu_from, from_inp)

    exchange_to = get_user_inp(menu_to, to_inp)

    https = f'https://api.frankfurter.dev/v2/rate/{exchange_from}/{exchange_to}'

    try:

        response = requests.get(https)
        
        if response.status_code == 200:
            data = response.json()
            rate = data["rate"]

            # ------

            while True:
                try:
                    amount = float(input('Nhập số tiền muốn đổi: '))
                    break

                except ValueError:
                    print('Nhập số, không phải chữ hay ký tự (!,.~#$%...)!')

            amount_exchanged = amount * rate

            result = f'''
            Kết Quả

                Đổi từ {exchange_from} -> {exchange_to}
                Số tiền: {amount} ({exchange_from})
                -----
                Kết quả: {amount_exchanged} ({exchange_to})
            '''

            print(result)

            break

        else:
            print(f' Lỗi {response.status_code}')

            menu_retry = '''
                Vui lòng chọn:

                    1. Thử lại
                    2. Thoát
            '''

            retry_inp = 0

            while retry_inp not in range(1,3):
                print(menu_retry)

                try:
                    retry_inp = int(input('Nhập số theo lựa chọn: '))

                    if retry_inp not in range(1,3):
                        print('Nhập đúng số trong menu!')
                        
                except ValueError:
                    print('Nhập đúng số trong menu!')

            if retry_inp == 1:
                continue
            elif retry_inp == 2:
                break

    except requests.exceptions.ConnectionError:
        print('Không thể kết nối, hãy kiểm tra mạng.')
        break




# contact = [
#     {"Name": "An", "Phone": "111"},
#     {"Name": "An", "Phone": "222"},
#     {"Name": "Bình", "Phone": "222"}
# ]

# for person in contact:
#     if person["Name"] == "An":
#         print(person["Phone"])