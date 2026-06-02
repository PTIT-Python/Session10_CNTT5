cart_items = [
        ["P001", "Dien thoai iPhone 15", 1, 25000000],
        ["P002", "Op lung Silicon", 2, 150000]
    ]

# Tổng số lượng tất cả sản phẩm
total_quantity = 0

for item in cart_items:
    total_quantity += item[2]

print(total_quantity)

# Tổng tiền
total_price = 0

for item in cart_items:
    total_price += item[2] * item[3]
    
print(total_price)