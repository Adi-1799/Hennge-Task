def process_numbers(nums):
    non_negative_nums = filter(lambda x: x >= 0, nums)
    squared_nums = map(lambda x: x * x, non_negative_nums)
    sum_of_nums = sum(squared_nums)

    return sum_of_nums


def solve_a_case():
    num_count = int(input())
    num_line = input().split()
    return process_numbers(map(int, num_line[:num_count]))


def main():
    test_cases = int(input())
    result = map(lambda _: solve_a_case(), range(test_cases))
    print(*result, sep='\n')


if __name__ == "__main__":
    main()
