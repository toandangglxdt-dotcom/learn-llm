



inp_receipt_amt = input('Nhập số tiền hóa đơn: ')
inp_percent_tip = input('Nhập tỷ lệ TIP: ')
tip = int(inp_receipt_amt)*float(inp_percent_tip)
total_bill = int(inp_receipt_amt) + int(tip)

print('Hóa đơn: ', inp_receipt_amt)
print('% TIP: ', inp_percent_tip)
print('$ TIP: ', tip)
print('-----')
print('Tổng tiền trả: ', total_bill)
