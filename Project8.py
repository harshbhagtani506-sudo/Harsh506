import numpy as np

print("Welcome to the NumPy Analyzer!")

arr = None

while True:
    print("\n1. Create a NumPy Array")
    print("2. Perform Mathematical Operations")
    print("3. Combine or Split Arrays")
    print("4. Search, Sort, or Filter Arrays")
    print("5. Compute Aggregates and Statistics")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    # 1. Array Creation
    if choice == 1:
        print("\n1. 1D Array")
        print("2. 2D Array")
        print("3. 3D Array")

        ch = int(input("Enter array type: "))

        if ch == 1:
            n = int(input("Enter number of elements: "))
            arr = np.array(list(map(int, input("Enter elements: ").split())))

        elif ch == 2:
            r = int(input("Enter rows: "))
            c = int(input("Enter columns: "))
            data = list(map(int, input("Enter elements: ").split()))
            arr = np.array(data).reshape(r, c)

        elif ch == 3:
            x = int(input("Enter blocks: "))
            r = int(input("Enter rows: "))
            c = int(input("Enter columns: "))
            data = list(map(int, input("Enter elements: ").split()))
            arr = np.array(data).reshape(x, r, c)

        print("Array created successfully:")
        print(arr)

        print("\n1. Indexing")
        print("2. Slicing")
        op = int(input("Enter your choice: "))

        if op == 1:
            print("Element:", arr.flat[int(input("Enter index: "))])

        elif op == 2:
            start = int(input("Enter start index: "))
            end = int(input("Enter end index: "))
            print("Sliced Array:")
            print(arr.flat[start:end])

    # 2. Mathematical Operations
    elif choice == 2:
        if arr is None:
            print("Create an array first!")
            continue

        print("\n1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        op = int(input("Enter your choice: "))
        data = list(map(int, input("Enter same-size array elements: ").split()))
        arr2 = np.array(data).reshape(arr.shape)

        print("Original Array:")
        print(arr)
        print("Second Array:")
        print(arr2)

        if op == 1:
            print("Result of Addition:")
            print(arr + arr2)
        elif op == 2:
            print("Result of Subtraction:")
            print(arr - arr2)
        elif op == 3:
            print("Result of Multiplication:")
            print(arr * arr2)
        elif op == 4:
            print("Result of Division:")
            print(arr / arr2)

    # 3. Combine or Split Arrays
    elif choice == 3:
        if arr is None:
            print("Create an array first!")
            continue

        print("\n1. Combine Arrays")
        print("2. Split Array")

        op = int(input("Enter your choice: "))

        if op == 1:
            data = list(map(int, input("Enter another array elements: ").split()))
            arr2 = np.array(data).reshape(arr.shape)

            print("Combined Array:")
            print(np.concatenate((arr, arr2), axis=0))

        elif op == 2:
            parts = int(input("Enter number of parts: "))
            print("Split Arrays:")
            print(np.array_split(arr, parts, axis=0))

    # 4. Search, Sort, and Filter
    elif choice == 4:
        if arr is None:
            print("Create an array first!")
            continue

        print("\n1. Search a value")
        print("2. Sort the array")
        print("3. Filter values")

        op = int(input("Enter your choice: "))

        if op == 1:
            value = int(input("Enter value to search: "))
            print("Position:", np.where(arr == value))

        elif op == 2:
            print("Sorted Array:")
            print(np.sort(arr, axis=-1))

        elif op == 3:
            value = int(input("Enter minimum value: "))
            print("Filtered Array:")
            print(arr[arr > value])

    # 5. Aggregates and Statistics
    elif choice == 5:
        if arr is None:
            print("Create an array first!")
            continue

        print("\n1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")

        op = int(input("Enter your choice: "))

        if op == 1:
            print("Sum:", np.sum(arr))
        elif op == 2:
            print("Mean:", np.mean(arr))
        elif op == 3:
            print("Median:", np.median(arr))
        elif op == 4:
            print("Standard Deviation:", np.std(arr))
        elif op == 5:
            print("Variance:", np.var(arr))

    # 6. Exit
    elif choice == 6:
        print("Thank you for using the NumPy Analyzer!")
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
