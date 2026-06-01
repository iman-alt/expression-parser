# Expression Parser

A mathematical expression parser and evaluator built in Python from scratch — no `eval()` used.

## Features

- Supports addition, subtraction, multiplication, division
- Supports exponentiation with `^`
- Handles brackets and operator precedence (BODMAS)
- Handles negative numbers
- Built with a Lexer and recursive descent Parser

## Usage

```bash
python parser.py
```

Then type any math expression and press Enter.

## Example

Enter expression: (3 + 4) * 2
= 14
Enter expression: 2 ^ 8
= 256
Enter expression: 10 / 2 + 3 * 4
= 17
## How it works

1. **Lexer** — reads the expression character by character and breaks it into tokens (numbers, operators, brackets)
2. **Parser** — takes those tokens and evaluates them following BODMAS rules using recursive descent parsing

This is the same technique used in real compilers and interpreters.

## Tech

- Python 3
- No external libraries