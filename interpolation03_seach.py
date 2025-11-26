def linear_search(key, arr):
    print("\n--- Linear Search ---")
    for i in range(len(arr)):
        print(f"Check index {i} = {arr[i]}")
        if arr[i] == key:
            return i
    return -1


def binary_search(key, arr):
    print("\n--- Binary Search ---")
    lo, hi = 0, len(arr) - 1
    comparisor = 1

    while lo <= hi:
        print("Comparison", comparisor)
        comparisor += 1

        mid = (lo + hi) // 2
        print("lo:", lo, "hi:", hi, "mid:", mid)

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            lo = mid + 1
        else:
            hi = mid - 1

    return -1


def interpolation_search(key, arr):
    print("\n--- Interpolation Search ---")
    lo = 0
    hi = len(arr) - 1
    comparisor = 1

    while lo <= hi and arr[lo] != arr[hi]:
        print("Comparison", comparisor)
        comparisor += 1

        mid = lo + (((hi - lo) * (key - arr[lo])) // (arr[hi] - arr[lo]))
        print("lo:", lo, "hi:", hi, "mid:", mid)

        if mid < 0 or mid >= len(arr):
            break

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            lo = mid + 1
        else:
            hi = mid - 1

    return -1


# ==============================
#        MAIN MENU
# ==============================
def main_menu():
    arr = [10, 14, 19, 26, 27, 31, 33, 35, 42, 44]

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. แสดง Array")
        print("2. ค้นหา (Linear / Binary / Interpolation)")
        print("q. ออกจากโปรแกรม")
        print("================================")

        choice = input("เลือกเมนู (1-3): ")

        if choice == "1":
            print("\nArray =", arr)

        elif choice == "2":
            print("\n--- เลือกวิธีค้นหา ---")
            print("1. Linear Search")
            print("2. Binary Search")
            print("3. Interpolation Search")
            print("4. กลับเมนูหลัก")

            s = input("เลือก (1-4): ")

            if s == "4":
                continue

            key = int(input("กรอกค่าที่ต้องการค้นหา: "))

            if s == "1":
                idx = linear_search(key, arr)
                method = "Linear Search"

            elif s == "2":
                idx = binary_search(key, arr)
                method = "Binary Search"

            elif s == "3":
                idx = interpolation_search(key, arr)
                method = "Interpolation Search"

            else:
                print("เลือกผิด! กลับสู่เมนูหลัก")
                continue

            # แสดงผล
            print("\n=== ผลลัพธ์ด้วย", method, "===")
            if idx != -1:
                print("พบข้อมูลที่ index =", idx, "(ลำดับที่", idx + 1, ")")
            else:
                print("ไม่พบข้อมูล")

        elif choice == "q":
            print("ออกจากโปรแกรม...")
            break

        else:
            print("เลือกไม่ถูกต้อง! กรุณาลองใหม่")


# ===== RUN =====
main_menu()
