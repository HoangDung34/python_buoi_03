arr = []

for i in range(10):
    number = int(input(f"Nhập phần tử thứ {i}: "))
    arr.append(number)

count = 0

print("Các số lớn hơn hoặc bằng 10 là:")

for number in arr:
    if number >= 10:
        print(number, end=" ")
        count += 1

if count == 0:
    print("Không có số nào lớn hơn hoặc bằng 10")
else:
    print("\nCó", count, "số lớn hơn hoặc bằng 10")