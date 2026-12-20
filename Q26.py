def segregate_evens(arr):
    slow = 0

    for fast in range(len(arr)):
        if arr[fast] % 2 == 0:
            arr[slow], arr[fast] = arr[fast], arr[slow]
            slow += 1

    return arr


n = int(input())
arr = list(map(int, input().split()))

segregate_evens(arr)

print("Array after segregation:", *arr)
