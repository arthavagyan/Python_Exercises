def ft_count_harvest_recursive() -> None:
    a = int(input("Days until harvest: "))
    ft_recursive_function(a)
    print("Harvest time!")


def ft_recursive_function(a) -> None:
    if a > 0:
        ft_recursive_function(a - 1)
    print(f"Day {a}")
