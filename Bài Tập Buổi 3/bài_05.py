arr = []

n = int(input("Nhập số lượng phần tử n = "))

if n < 0:
    print("Số lượng phần tử không được âm")
elif n == 0:
    print("Mảng không có phần tử")
else:
    for i in range(n):
        char = input(f"Nhập phần tử thứ {i}: ")
        arr.append(char)

    total = 0
    found = False

    for char in arr:
        if char.lstrip("-").isdigit():
            total += int(char)
            found = True

    if found:
        print("Tổng các ký tự số là:", total)
    else:
        print("Không có phần tử nào là số")