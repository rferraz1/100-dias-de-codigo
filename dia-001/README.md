🇧🇷 [Leia em português](README.pt-BR.md)

# Day 001 — FizzBuzz with multiple counting

## Problem statement

Write a function that takes a number `n` and prints the numbers from 1 to `n`, replacing:

- multiples of 3 with `"Fizz"`
- multiples of 5 with `"Buzz"`
- multiples of 3 and 5 with `"FizzBuzz"`

At the end, return how many `"Fizz"`, `"Buzz"`, and `"FizzBuzz"` were printed.

## Reasoning

The classic FizzBuzz tests whether basic conditional logic is solid, but the interesting part here is the counting: instead of just printing, I need to accumulate state (counters) while iterating. The order of the `if` statements matters — checking `n % 15` first (or `n % 3 and n % 5`) avoids the combined case accidentally falling into the isolated `Fizz` or `Buzz` branch.

## Solution (Python)

See [`solution.py`](./solution.py).
