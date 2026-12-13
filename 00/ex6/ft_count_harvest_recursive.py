def ft_count_harvest_recursive_helper(index: int, limit: int) -> None:
    if index == limit + 1:
        return
    else:
        print(f"Day {index}")
        ft_count_harvest_recursive_helper(index + 1, limit)


def ft_count_harvest_recursive() -> None:
    user_input = int(input("Days until harvest: "))
    i = 1
    ft_count_harvest_recursive_helper(i, user_input)
    print("Harvest time!")
