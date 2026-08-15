def fizzbuzz_com_contagem(n):
    contadores = {"Fizz": 0, "Buzz": 0, "FizzBuzz": 0}

    for i in range(1, n + 1):
        if i % 15 == 0:
            resultado = "FizzBuzz"
        elif i % 3 == 0:
            resultado = "Fizz"
        elif i % 5 == 0:
            resultado = "Buzz"
        else:
            resultado = str(i)

        print(resultado)

        if resultado in contadores:
            contadores[resultado] += 1

    return contadores


if __name__ == "__main__":
    contagem = fizzbuzz_com_contagem(20)
    print("\nContagem final:", contagem)
