arr = []

for i in range(10):
    number = int(input(f"Nhập phần tử thứ {i}: "))
    arr.append(number)

if len(arr) == 0:
    print("Không có số lớn nhất")
else:
    max_number = arr[0]
    max_index = 0

    for i in range(len(arr)):
        if arr[i] > max_number:
            max_number = arr[i]
            max_index = i

    print("Số lớn nhất:", max_number)
    print("Vị trí:", max_index)