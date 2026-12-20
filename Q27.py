def book_budget(prices, budget):
    left = 0
    right = len(prices) - 1

    while left < right:
        total = prices[left] + prices[right]

        if total == budget:
            return True
        elif total < budget:
            left += 1
        else:
            right -= 1

    return False


n = int(input())
prices = list(map(int, input().split()))
budget = int(input())

print(book_budget(prices, budget))
