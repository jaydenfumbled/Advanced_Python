"""
Assignment 07: Fractional Knapsack Problem (Greedy technique)

Compares three greedy strategies on the same data:
    1. Greedy by profit  (highest profit first)
    2. Greedy by weight  (lightest item first)
    3. Greedy by ratio   (highest profit/weight first)  -> the optimal one

Time complexity: O(n log n) because of sorting.
"""


def greedy_knapsack(profits, weights, capacity, key):
    """
    Generic greedy fractional knapsack.
    `key` decides the order in which objects are picked.
    Returns (total_profit, chosen) where chosen is a list of
    (object_number, profit, weight, fraction_taken).
    """
    n = len(profits)
    order = sorted(range(n), key=key)

    total_profit = 0.0
    remaining = capacity
    chosen = []

    for i in order:
        if remaining <= 0:
            break
        if weights[i] <= remaining:                  # whole object fits
            total_profit += profits[i]
            remaining -= weights[i]
            chosen.append((i + 1, profits[i], weights[i], 1.0))
        else:                                        # take only a fraction
            fraction = remaining / weights[i]
            total_profit += profits[i] * fraction
            chosen.append((i + 1, profits[i], weights[i], fraction))
            remaining = 0

    return total_profit, chosen


def fractional_knapsack(profits, weights, capacity):
    """The correct algorithm: greedy by profit/weight ratio."""
    return greedy_knapsack(profits, weights, capacity,
                           key=lambda i: -(profits[i] / weights[i]))


def print_result(title, total, chosen):
    print(f"\n{title}")
    for obj, p, w, frac in chosen:
        print(f"   Object {obj}: profit={p:<3} weight={w:<3} fraction taken={frac:.2f}")
    print(f"   Total profit = {round(total, 2)}")


if __name__ == "__main__":
    profits = [25, 24, 15]
    weights = [18, 15, 10]
    capacity = 20

    print(f"Profits : {profits}")
    print(f"Weights : {weights}")
    print(f"Ratios  : {[round(p / w, 2) for p, w in zip(profits, weights)]}")
    print(f"Capacity: {capacity}")

    by_profit = greedy_knapsack(profits, weights, capacity, key=lambda i: -profits[i])
    by_weight = greedy_knapsack(profits, weights, capacity, key=lambda i: weights[i])
    by_ratio = fractional_knapsack(profits, weights, capacity)

    print_result("Strategy 1 - Greedy by Profit", *by_profit)
    print_result("Strategy 2 - Greedy by Weight", *by_weight)
    print_result("Strategy 3 - Greedy by Profit/Weight Ratio", *by_ratio)

    print("\nStrategy comparison:")
    print(f"   {'Strategy':<18}{'Total Profit':<15}Optimal?")
    best = max(by_profit[0], by_weight[0], by_ratio[0])
    for name, (total, _) in [("Greedy by Profit", by_profit),
                             ("Greedy by Weight", by_weight),
                             ("Greedy by Ratio", by_ratio)]:
        print(f"   {name:<18}{round(total, 2):<15}{'Yes' if total == best else 'No'}")

    # Try it yourself example from the slides (expected answer 240)
    total, _ = fractional_knapsack([60, 100, 120], [10, 20, 30], 50)
    print(f"\nTry-it-yourself example (profits [60,100,120], weights [10,20,30], M=50): "
          f"maximum profit = {round(total, 2)}")
