arr = []

while True:
    print("\n================== MENU ===================")
    print("1. Nhập mảng")
    print("2. Hiển thị mảng")
    print("3. In số chẵn và tính tổng")
    print("4. Tìm số lớn nhất và nhỏ nhất")
    print("5. In số nguyên tố và tính tổng")
    print("6. Thống kê số lần xuất hiện")
    print("7. Thêm phần tử vào vị trí chỉ định")
    print("8. Thoát")
    print("============================================")

    choice = int(input("Lựa chọn của bạn: "))

    if choice == 1:
        arr = []

        n = int(input("Nhập số lượng phần tử: "))

        for i in range(n):
            number = int(input(f"Nhập phần tử thứ {i}: "))
            arr.append(number)

        print("Nhập mảng thành công!")

    elif choice == 2:
        print("Mảng hiện tại:", arr)

    elif choice == 3:
        total = 0

        print("Các số chẵn là:")

        for number in arr:
            if number % 2 == 0:
                print(number, end=" ")
                total += number

        print("\nTổng số chẵn là:", total)

    elif choice == 4:
        if len(arr) == 0:
            print("Mảng rỗng")
        else:
            max_number = arr[0]
            min_number = arr[0]

            for number in arr:
                if number > max_number:
                    max_number = number

                if number < min_number:
                    min_number = number

            print("Số lớn nhất:", max_number)
            print("Số nhỏ nhất:", min_number)

    elif choice == 5:
        total = 0

        print("Các số nguyên tố là:")

        for number in arr:
            if number > 1:
                is_prime = True

                for i in range(2, number):
                    if number % i == 0:
                        is_prime = False
                        break

                if is_prime:
                    print(number, end=" ")
                    total += number

        print("\nTổng số nguyên tố là:", total)

    elif choice == 6:
        x = int(input("Nhập số cần thống kê: "))

        count = 0

        for number in arr:
            if number == x:
                count += 1

        print(f"Số {x} xuất hiện {count} lần")

    elif choice == 7:
        value = int(input("Nhập giá trị cần thêm: "))
        index = int(input("Nhập vị trí cần thêm: "))

        if 0 <= index <= len(arr):
            arr.insert(index, value)
            print("Thêm thành công!")
        else:
            print("Vị trí không hợp lệ!")

    elif choice == 8:
        print("Thoát chương trình...")
        break

    else:
        print("Lựa chọn không hợp lệ!")