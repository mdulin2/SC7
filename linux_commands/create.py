import random
random.seed(13)  # deterministic; change seed for different position
common = 'SC7{r9Fv2kQb7Xz1Lm3P}'   # the repeated flag (9999 occurrences)
with open('flag3.txt') as flagfile:
    unique = flagfile.read().strip()
n = 1000000

unique_pos = random.randint(1, n)  # which line will be unique
with open('flags.txt', 'w') as f:
    for i in range(1, n+1):
        f.write(unique + '\n' if i == unique_pos else common + '\n')

print(f"Wrote {n} lines to flags.txt; unique flag at line {unique_pos}")
