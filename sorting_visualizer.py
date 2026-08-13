
import time
import os


# ---------------------------------------
# TERMINAL DISPLAY
# ---------------------------------------

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def display_array(arr, message=""):
    clear_screen()

    print("=" * 60)
    print("             SORTING VISUALIZER")
    print("=" * 60)

    if message:
        print(f"\n{message}\n")

    if not arr:
        return

    # Find the largest value
    max_value = max(arr)

    print()

    for item in arr:

        # Calculate bar length
        bar_length = int((item / max_value) * 40)

        bar = "█" * bar_length

        print(f"{item:>4} | {bar}")

    print("\n" + "=" * 60)

    time.sleep(0.3)

# ---------------------------------------
# SELECTION SORT
# ---------------------------------------

def selection_sort(arr):
    arr = arr.copy()

    for i in range(len(arr)):
        min_index = i

        for j in range(i + 1, len(arr)):

            display_array(
                arr,
                f"Selection Sort\nComparing: {arr[min_index]} and {arr[j]}"
            )

            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

            #temp = arr[i]
                # arr[i] = arr[min_index]
                # arr[min_index] = temp

        display_array(
            arr,
            f"Selection Sort\nSwapping: {arr[i]} and {arr[min_index]}"
        )

    return arr


# ---------------------------------------
# BUBBLE SORT
# ---------------------------------------

def bubble_sort(arr):
    arr = arr.copy()

    n = len(arr)

    for i in range(n):

        for j in range(0, n - i - 1):

            display_array(
                arr,
                f"Bubble Sort\nComparing: {arr[j]} and {arr[j + 1]}"
            )

            if arr[j] > arr[j + 1]:

                arr[j], arr[j + 1] = arr[j + 1], arr[j]

                display_array(
                    arr,
                    f"Bubble Sort\nSwapping: {arr[j]} and {arr[j + 1]}"
                )

    return arr


# ---------------------------------------
# INSERTION SORT
# ---------------------------------------

def insertion_sort(arr):
    arr = arr.copy()

    for i in range(1, len(arr)):

        key = arr[i]
        j = i - 1

        display_array(
            arr,
            f"Insertion Sort\nCurrent value: {key}"
        )

        while j >= 0 and arr[j] > key:

            arr[j + 1] = arr[j]

            display_array(
                arr,
                f"Insertion Sort\nMoving {arr[j]} to the right"
            )

            j -= 1

        arr[j + 1] = key

        display_array(
            arr,
            f"Insertion Sort\nInserted: {key}"
        )

    return arr


# ---------------------------------------
# MERGE SORT
# ---------------------------------------

def merge_sort(arr):
    arr = arr.copy()

    def merge(left, right):

        result = []

        while left and right:

            if left[0] <= right[0]:
                result.append(left.pop(0))
            else:
                result.append(right.pop(0))

            display_array(
                result,
                "Merge Sort\nMerging..."
            )

        result.extend(left)
        result.extend(right)

        return result

    def sort(items):

        if len(items) <= 1:
            return items

        middle = len(items) // 2

        left = sort(items[:middle])
        right = sort(items[middle:])

        display_array(
            items,
            f"Merge Sort\nSplitting: {items}"
        )

        return merge(left, right)

    return sort(arr)


# ---------------------------------------
# QUICK SORT
# ---------------------------------------

def quick_sort(arr):
    arr = arr.copy()

    def sort(items):

        if len(items) <= 1:
            return items

        pivot = items[-1]

        left = []
        right = []

        for item in items[:-1]:

            display_array(
                items,
                f"Quick Sort\nPivot: {pivot}\nComparing: {item}"
            )

            if item <= pivot:
                left.append(item)
            else:
                right.append(item)

        display_array(
            items,
            f"Quick Sort\nPivot: {pivot}"
        )

        return sort(left) + [pivot] + sort(right)

    return sort(arr)


# ---------------------------------------
# GET DATA
# ---------------------------------------

def get_data():

    while True:

        print("\nChoose your data type:")
        print("1. Numbers")
        print("2. Characters")
        print("3. Words")

        choice = input("\nEnter choice: ")

        if choice == "1":

            user_input = input(
                "\nEnter numbers separated by spaces:\n> "
            )

            try:
                return [int(x) for x in user_input.split()]
            except ValueError:
                print("\nPlease enter valid numbers.")

        elif choice == "2":

            user_input = input(
                "\nEnter characters separated by spaces:\n> "
            )

            return user_input.split()

        elif choice == "3":

            user_input = input(
                "\nEnter words separated by spaces:\n> "
            )

            return user_input.split()

        else:

            print("\nInvalid choice. Try again.")


# ---------------------------------------
# SORTING MENU
# ---------------------------------------

def sorting_menu(data):

    while True:

        clear_screen()

        print("=" * 60)
        print("             SORTING VISUALIZER")
        print("=" * 60)

        print("\nCurrent Data:")
        print(data)

        print("\nChoose a sorting algorithm:")
        print("1. Selection Sort")
        print("2. Bubble Sort")
        print("3. Insertion Sort")
        print("4. Merge Sort")
        print("5. Quick Sort")
        print("6. Enter New Data")
        print("7. Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":

            sorted_data = selection_sort(data)

        elif choice == "2":

            sorted_data = bubble_sort(data)

        elif choice == "3":

            sorted_data = insertion_sort(data)

        elif choice == "4":

            sorted_data = merge_sort(data)

        elif choice == "5":

            sorted_data = quick_sort(data)

        elif choice == "6":

            data = get_data()
            continue

        elif choice == "7":

            print("\nGoodbye!")
            break

        else:

            print("\nInvalid choice.")
            time.sleep(1)
            continue

        clear_screen()

        print("=" * 60)
        print("                 SORT COMPLETE")
        print("=" * 60)

        print("\nOriginal:")
        print(data)

        print("\nSorted:")
        print(sorted_data)

        input("\nPress ENTER to return to the menu...")

        data = sorted_data


# ---------------------------------------
# MAIN PROGRAM
# ---------------------------------------

def main():

    clear_screen()

    print("=" * 60)
    print("             SORTING VISUALIZER")
    print("=" * 60)

    print("\nWelcome!")

    data = get_data()

    sorting_menu(data)


# ---------------------------------------
# RUN PROGRAM
# ---------------------------------------

if __name__ == "__main__":
    main()