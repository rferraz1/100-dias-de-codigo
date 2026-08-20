def fizzbuzz_with_counting(n):
    counters = {"Fizz": 0, "Buzz": 0, "FizzBuzz": 0}

    for i in range(1, n + 1):
        if i % 15 == 0:
            result = "FizzBuzz"
        elif i % 3 == 0:
            result = "Fizz"
        elif i % 5 == 0:
            result = "Buzz"
        else:
            result = str(i)

        print(result)

        if result in counters:
            counters[result] += 1

    return counters


if __name__ == "__main__":
    count = fizzbuzz_with_counting(20)
    print("\nFinal count:", count)
