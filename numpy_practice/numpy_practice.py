



import numpy as np

payment = np.arange(start = 10, stop = 130, step = 10)

# 1
payment_by_quarter = payment.reshape(4, 3) # 4 quý x 3 tháng

print()
print(payment_by_quarter)


# 2, Tổng số thu theo quý
quarter_total = payment_by_quarter.sum(axis = 1)

print()
print('2, Số thu theo quý: ')

for i in range(len(quarter_total)):
    print(f'- Quý {i+1}: {quarter_total[i]}')

# 3, Trùng bình tháng thứ n mỗi quý

month_in_quarter_total = payment_by_quarter.sum(axis = 0)
month_in_quarter_mean = payment_by_quarter.mean(axis = 0) 

# NOTE -----
# .mean() --> trung bình
# .median() --> trung vị

print()
print('3, Trung bình tháng thứ n mỗi quý: ')

for i in range(len(month_in_quarter_total)):
    # print(f'- Trung bình tháng thứ {i+1}: {month_in_quarter_total[i] / payment_by_quarter.shape[0]}')
    print(f'- Trung bình tháng thứ {i+1}: {month_in_quarter_mean[i]}')

# 4, Tính ma trận tiền thu sau khi nhân theo hệ số theo từng quý
rate = [1.0, 1.1, 1.2, 1.5]
arr_rate = np.array(rate).reshape(4,1) # reshape để tính ma trận, quy tắc "bằng nhau hoặc một bên bằng 1"
bonus = payment_by_quarter * arr_rate

print()
print('Ma trận tiền thu sau khi nhân theo hệ số theo từng quý')
print(bonus)