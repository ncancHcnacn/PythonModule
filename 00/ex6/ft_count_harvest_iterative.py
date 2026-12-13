def ft_count_harvest_iterative() -> None:
    user_input = int(input("Days until harvest: "))
    i = 1
    for i in range(1, user_input + 1):
        print(f"Day {i}")
    print("Harvest time!")
