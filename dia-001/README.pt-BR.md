🇺🇸 [Read in English](README.md)

# Dia 001 — FizzBuzz com contagem de múltiplos

## Enunciado

Escreva uma função que recebe um número `n` e imprime os números de 1 até `n`, substituindo:

- múltiplos de 3 por `"Fizz"`
- múltiplos de 5 por `"Buzz"`
- múltiplos de 3 e 5 por `"FizzBuzz"`

No final, retorne quantos `"Fizz"`, `"Buzz"` e `"FizzBuzz"` foram impressos.

## Raciocínio

O clássico FizzBuzz testa se a lógica condicional básica está sólida, mas a parte interessante aqui é a contagem: em vez de só imprimir, preciso acumular estado (contadores) enquanto itero. A ordem dos `if` importa — checar `n % 15` primeiro (ou `n % 3 and n % 5`) evita que o caso combinado caia acidentalmente no `Fizz` ou `Buzz` isolado.

## Solução (Python)

Ver [`solution.py`](./solution.py).
