arr = []

n = int(input("Nhập số lượng phần tử n = "))

if n < 0:
    print("Số lượng phần tử không hợp lệ")

elif n == 0:
    print("Mảng không có phần tử")

else:
    for i in range(n):
        number = float(input(f"Nhập phần tử thứ {i}: "))
        arr.append(number)

    count = 0

    for number in arr:
        if number < 0 and number == int(number):
            count += 1

    print("Số lượng số nguyên âm là:", count)