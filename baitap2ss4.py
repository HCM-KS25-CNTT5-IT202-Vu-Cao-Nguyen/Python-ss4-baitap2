from calendar import day_abbr

total_revenue = 0
avg_revenue = 0
day_revenue = 0
count = 0
for i in range(1,8):
    day_revenue = float(input(f"Nhập vào doanh thu của ngày {i}: "))
    total_revenue += day_revenue
    if day_revenue >= 5000000:
        count += 1
print(f"Tổng doanh thu cả tuần là: {total_revenue}")
avg_revenue = total_revenue / 7
print(f"Giá trung bình mỗi ngày là: {avg_revenue}")


print(f"Tổng số ngày đạt mục tiêu là: {count}")

