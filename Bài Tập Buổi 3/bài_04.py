arr = []

n = int(input("Nhập số lượng phần tử n = "))

if n == 0:
    print("Không có ký tự số")

else:
    for i in range(n):
        char = input(f"Nhập ký tự thứ {i}: ")
        arr.append(char)

    found = False

    print("Các ký tự số là:")

    for char in arr:
        if char.isdigit():
            print(char, end=" ")
            found = True

    if not found:
        print("Không có ký tự số")