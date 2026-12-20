def is_valid_drone_path(log):
    left = 0
    right = len(log) - 1

    while left < right:

        if log[left] not in "NSEW":
            left += 1
            continue

        if log[right] not in "NSEW":
            right -= 1
            continue

        if log[left] != log[right]:
            return False

        left += 1
        right -= 1

    return True


log = input()

print(is_valid_drone_path(log))
