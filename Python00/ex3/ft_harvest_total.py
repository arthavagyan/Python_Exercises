def ft_harvest_total() -> None:
    sum = 0
    for i in range(1, 4):
        a = int(input(f"Day {i} harvest: "))
        sum += a
    print(f"Total harvest: {sum}")
