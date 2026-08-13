# Import Python's time module so we can pause the program
import time

# Import Python's operating-system module so we can clear the terminal
import os


# ---------------------------------------
# TERMINAL DISPLAY
# ---------------------------------------

# Define a function that clears the terminal screen
def clear_screen():

    # Use "cls" on Windows and "clear" on Linux/macOS
    os.system("cls" if os.name == "nt" else "clear")


# Define a function that displays the array as visual bars
def display_array(arr, message=""):

    # Clear the previous frame from the terminal
    clear_screen()

    # Print a top border
    print("=" * 60)

    # Print the program title
    print("             SORTING VISUALIZER")

    # Print another border
    print("=" * 60)

    # Check if a message was provided
    if message:

        # Display the message
        print(f"\n{message}\n")

    # Check if the array is empty
    if not arr:

        # Stop the function if there is no data
        return

    # Find the largest value in the array
    max_value = max(arr)

    # Print an empty line for spacing
    print()

    # Loop through every value in the array
    for item in arr:

        # Calculate the size of the bar based on the value
        bar_length = int((item / max_value) * 40)

        # Create a bar using the █ character
        bar = "█" * bar_length

        # Print the number and its visual bar
        print(f"{item:>4} | {bar}")

    # Print a bottom border
    print("\n" + "=" * 60)

    # Pause for 0.3 seconds so we can see the animation
    time.sleep(0.3)


# ---------------------------------------
# SELECTION SORT
# ---------------------------------------

# Define the Selection Sort function
def selection_sort(arr):

    # Make a copy so the original list is not changed immediately
    arr = arr.copy()

    # Loop through every position in the array
    for i in range(len(arr)):

        # Assume the current position contains the smallest value
        min_index = i

        # Search the remaining unsorted part of the array
        for j in range(i + 1, len(arr)):

            # Display the values currently being compared
            display_array(
                arr,
                f"Selection Sort\nComparing: {arr[min_index]} and {arr[j]}"
            )

            # Check if the current value is smaller than the minimum
            if arr[j] < arr[min_index]:

                # Remember the position of the new smallest value
                min_index = j

        # Swap the smallest value with the current position
        arr[i], arr[min_index] = arr[min_index], arr[i]

        # Alternative longer way to perform the same swap:
        # temp = arr[i]
        # arr[i] = arr[min_index]
        # arr[min_index] = temp

        # Display the array after the swap
        display_array(
            arr,
            f"Selection Sort\nSwapping: {arr[i]} and {arr[min_index]}"
        )

    # Return the sorted array
    return arr


# ---------------------------------------
# BUBBLE SORT
# ---------------------------------------

# Define the Bubble Sort function
def bubble_sort(arr):

    # Make a copy of the original array
    arr = arr.copy()

    # Store the number of elements in the array
    n = len(arr)

    # Repeat the sorting process
    for i in range(n):

        # Compare neighboring elements
        for j in range(0, n - i - 1):

            # Display the two values currently being compared
            display_array(
                arr,
                f"Bubble Sort\nComparing: {arr[j]} and {arr[j + 1]}"
            )

            # Check if the left value is greater than the right value
            if arr[j] > arr[j + 1]:

                # Swap the two neighboring values
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

                # Display the array after the swap
                display_array(
                    arr,
                    f"Bubble Sort\nSwapping: {arr[j]} and {arr[j + 1]}"
                )

    # Return the sorted array
    return arr


# ---------------------------------------
# INSERTION SORT
# ---------------------------------------

# Define the Insertion Sort function
def insertion_sort(arr):

    # Make a copy of the original array
    arr = arr.copy()

    # Start from the second element because the first is already considered sorted
    for i in range(1, len(arr)):

        # Store the current value we want to insert
        key = arr[i]

        # Start comparing with the element immediately before the key
        j = i - 1

        # Display the current value being processed
        display_array(
            arr,
            f"Insertion Sort\nCurrent value: {key}"
        )

        # Continue while we have elements to check and they are bigger than key
        while j >= 0 and arr[j] > key:

            # Move the larger value one position to the right
            arr[j + 1] = arr[j]

            # Display the movement
            display_array(
                arr,
                f"Insertion Sort\nMoving {arr[j]} to the right"
            )

            # Move one position to the left
            j -= 1

        # Put the key into its correct position
        arr[j + 1] = key

        # Display the inserted value
        display_array(
            arr,
            f"Insertion Sort\nInserted: {key}"
        )

    # Return the sorted array
    return arr


# ---------------------------------------
# MERGE SORT
# ---------------------------------------

# Define the Merge Sort function
def merge_sort(arr):

    # Make a copy of the original array
    arr = arr.copy()

    # Define a helper function that merges two sorted lists
    def merge(left, right):

        # Create an empty list for the merged result
        result = []

        # Continue while both lists contain elements
        while left and right:

            # Check whether the first value on the left is smaller
            if left[0] <= right[0]:

                # Remove the first left value and add it to result
                result.append(left.pop(0))

            # Otherwise, use the first value from the right
            else:

                # Remove the first right value and add it to result
                result.append(right.pop(0))

            # Display the current merging process
            display_array(
                result,
                "Merge Sort\nMerging..."
            )

        # Add any remaining values from the left list
        result.extend(left)

        # Add any remaining values from the right list
        result.extend(right)

        # Return the merged list
        return result

    # Define a recursive function that splits and sorts the data
    def sort(items):

        # If there is one or zero elements, it is already sorted
        if len(items) <= 1:

            # Return the list unchanged
            return items

        # Find the middle position of the list
        middle = len(items) // 2

        # Recursively sort the left half
        left = sort(items[:middle])

        # Recursively sort the right half
        right = sort(items[middle:])

        # Display the current splitting process
        display_array(
            items,
            f"Merge Sort\nSplitting: {items}"
        )

        # Merge the sorted left and right halves
        return merge(left, right)

    # Start the recursive sorting process
    return sort(arr)


# ---------------------------------------
# QUICK SORT
# ---------------------------------------

# Define the Quick Sort function
def quick_sort(arr):

    # Make a copy of the original array
    arr = arr.copy()

    # Define a recursive sorting function
    def sort(items):

        # If there is one or zero elements, it is already sorted
        if len(items) <= 1:

            # Return the list unchanged
            return items

        # Choose the last element as the pivot
        pivot = items[-1]

        # Create a list for values smaller than or equal to the pivot
        left = []

        # Create a list for values greater than the pivot
        right = []

        # Loop through every item except the pivot
        for item in items[:-1]:

            # Display the current comparison
            display_array(
                items,
                f"Quick Sort\nPivot: {pivot}\nComparing: {item}"
            )

            # Check if the current item belongs on the left
            if item <= pivot:

                # Add the item to the left list
                left.append(item)

            # Otherwise, the item belongs on the right
            else:

                # Add the item to the right list
                right.append(item)

        # Display the pivot after partitioning
        display_array(
            items,
            f"Quick Sort\nPivot: {pivot}"
        )

        # Recursively sort left, put pivot in the middle, then sort right
        return sort(left) + [pivot] + sort(right)

    # Start Quick Sort with the original array copy
    return sort(arr)


# ---------------------------------------
# GET DATA
# ---------------------------------------

# Define a function that gets data from the user
def get_data():

    # Keep asking until the user provides a valid data type
    while True:

        # Display the data type menu
        print("\nChoose your data type:")

        # Option 1 allows numbers
        print("1. Numbers")

        # Option 2 allows characters
        print("2. Characters")

        # Option 3 allows words
        print("3. Words")

        # Ask the user to choose a data type
        choice = input("\nEnter choice: ")

        # Check if the user selected numbers
        if choice == "1":

            # Ask the user to enter numbers separated by spaces
            user_input = input(
                "\nEnter numbers separated by spaces:\n> "
            )

            # Try to convert the input into integers
            try:

                # Split the input and convert each value to an integer
                return [int(x) for x in user_input.split()]

            # Handle invalid number input
            except ValueError:

                # Tell the user that the numbers were invalid
                print("\nPlease enter valid numbers.")

        # Check if the user selected characters
        elif choice == "2":

            # Ask the user for characters separated by spaces
            user_input = input(
                "\nEnter characters separated by spaces:\n> "
            )

            # Split the characters into a list and return it
            return user_input.split()

        # Check if the user selected words
        elif choice == "3":

            # Ask the user for words separated by spaces
            user_input = input(
                "\nEnter words separated by spaces:\n> "
            )

            # Split the words into a list and return it
            return user_input.split()

        # Handle an invalid data type choice
        else:

            # Tell the user to try again
            print("\nInvalid choice. Try again.")


# ---------------------------------------
# SORTING MENU
# ---------------------------------------

# Define the main sorting menu
def sorting_menu(data):

    # Keep showing the menu until the user chooses Exit
    while True:

        # Clear the terminal
        clear_screen()

        # Print the top border
        print("=" * 60)

        # Print the program title
        print("             SORTING VISUALIZER")

        # Print the bottom border
        print("=" * 60)

        # Display the current data
        print("\nCurrent Data:")
        print(data)

        # Display the sorting options
        print("\nChoose a sorting algorithm:")

        # Selection Sort option
        print("1. Selection Sort")

        # Bubble Sort option
        print("2. Bubble Sort")

        # Insertion Sort option
        print("3. Insertion Sort")

        # Merge Sort option
        print("4. Merge Sort")

        # Quick Sort option
        print("5. Quick Sort")

        # Option to enter new data
        print("6. Enter New Data")

        # Option to exit the program
        print("7. Exit")

        # Ask the user for a menu choice
        choice = input("\nEnter choice: ")

        # If the user selects Selection Sort
        if choice == "1":

            # Run Selection Sort and save the result
            sorted_data = selection_sort(data)

        # If the user selects Bubble Sort
        elif choice == "2":

            # Run Bubble Sort and save the result
            sorted_data = bubble_sort(data)

        # If the user selects Insertion Sort
        elif choice == "3":

            # Run Insertion Sort and save the result
            sorted_data = insertion_sort(data)

        # If the user selects Merge Sort
        elif choice == "4":

            # Run Merge Sort and save the result
            sorted_data = merge_sort(data)

        # If the user selects Quick Sort
        elif choice == "5":

            # Run Quick Sort and save the result
            sorted_data = quick_sort(data)

        # If the user wants to enter new data
        elif choice == "6":

            # Get new data from the user
            data = get_data()

            # Restart the menu loop
            continue

        # If the user wants to exit
        elif choice == "7":

            # Print goodbye message
            print("\nGoodbye!")

            # Stop the while loop
            break

        # Handle an invalid menu choice
        else:

            # Tell the user the choice was invalid
            print("\nInvalid choice.")

            # Wait one second before showing the menu again
            time.sleep(1)

            # Restart the menu loop
            continue

        # Clear the terminal after sorting is complete
        clear_screen()

        # Print the top border
        print("=" * 60)

        # Tell the user sorting has finished
        print("                 SORT COMPLETE")

        # Print the bottom border
        print("=" * 60)

        # Display the original data
        print("\nOriginal:")
        print(data)

        # Display the sorted data
        print("\nSorted:")
        print(sorted_data)

        # Wait for the user before returning to the menu
        input("\nPress ENTER to return to the menu...")

        # Make the sorted data the current data
        data = sorted_data


# ---------------------------------------
# MAIN PROGRAM
# ---------------------------------------

# Define the main function that starts the program
def main():

    # Clear the terminal when the program starts
    clear_screen()

    # Print the top border
    print("=" * 60)

    # Print the program title
    print("             SORTING VISUALIZER")

    # Print the bottom border
    print("=" * 60)

    # Display a welcome message
    print("\nWelcome!")

    # Ask the user to enter their data
    data = get_data()

    # Start the sorting menu with the user's data
    sorting_menu(data)


# ---------------------------------------
# RUN PROGRAM
# ---------------------------------------

# Check if this Python file is being run directly
if __name__ == "__main__":

    # Start the main function
    main()