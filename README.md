# IRP2 Programming Problems

- Name: Nishant Sharma
- Roll No: 2481188

Three Python problems that read from standard input.

## Problems

| File | Task | Example input | Output |
|------|------|---------------|--------|
| `problems/p1_reverse_words.py` | Reverse word order | `I love coding` | `coding love I` |
| `problems/p2_binary_search.py` | Binary search, 0-based index or -1 | `5` / `1 3 5 7 9` / `7` | `3` |
| `problems/p3_digit_sum.py` | Digit sum using recursion only | `9875` | `29` |

## How to run

Requires Python 3.8 or newer.

```bash
python problems/p1_reverse_words.py
```

Type the input and press Enter. To feed a test file instead:

```bash
python problems/p2_binary_search.py < tests/p2_input.txt
```

(On Windows use `py` instead of `python` if needed.)

## How to test

Each problem has `tests/pN_input.txt` and `tests/pN_expected.txt`. Run all of them:

```bash
python run_tests.py
```

Every line should print `PASS`.
