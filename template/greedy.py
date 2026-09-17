def greedy_algorithm(items, constraints):
    # 1. Sort: order options from best to worst based on a greedy rule
    # ex: highest value, lowest cost, earliest deadline
    items.sort()
    solution = []
    # 2. iterate & take the immediate best item that fits
    for item in items:
        if is_valid(item, constraints):
            solution.append(item)
            update_constraints(item, constraints)
            # ex: wallet_balance -= item.price

    return solution