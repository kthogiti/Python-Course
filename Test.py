import random


def add_numbers(first: int, second: int) -> int:
	return first + second


def main() -> None:
	first = random.randint(1, 100)
	second = random.randint(1, 100)
	print(f"The sum of {first} and {second} is {add_numbers(first, second)}")


if __name__ == "__main__":
	main()