def total_revenue():
    sum_bill = 0
    sum_revenue = 0
    bill_big = 0
    while True:
        sum_bill += 1
        bill = int(input(f"Khách hàng {sum_bill} - Nhập giá trị hóa đơn: "))
        sum_revenue += bill
        if bill >= 1000000: bill_big += 1

        next_receive = input("Có muốn nhận tiếp không? (C/K): ").upper()
        if next_receive == "K": break

    print("\n--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
    print(f"Tổng số hóa đơn đã lý: {sum_bill} hóa đơn.")
    print(f"Tổng doanh thu ngày hôm nay: {sum_revenue} VND")
    print(f"Số hóa đơn lớn (>= 1000000): {bill_big}")

    if bill_big > 0:
        proportion = (bill_big / sum_bill) * 100
        print(f"Tỷ lệ hóa đơn đạt: {proportion:.1f}% trên tỏngo đơn hàng.")
    else:
        print("Tỷ lệ hóa đơn đạt: 0.0%")


if __name__ == "__main__":
    total_revenue() 