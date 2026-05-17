arr = []

n = int(input("Nhập số lượng phần tử n = "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
elif n == 0:
    print("Mảng không có phần tử nào")
else:
    for i in range(n):
        number = int(input(f"Nhập phần tử thứ {i}: "))
        arr.append(number)

    max_1 = arr[0]
    for number in arr:
        if number > max_1:
            max1 = number
    max_2 = arr[0]

    for number in arr:
        if number > max_2 and number != max_1:
            max_2 = number

    print("Số lớn thứ 2 là:", max_2)