# python

Personal Python practice, working toward Agentic AI development.

One file per topic, numbered in learning order. Each file is standalone — run it on its own.

| File | Covers |
| --- | --- |
| `1_basics.py` | variables, dynamic typing, `type()`, `input()` |
| `2_mutable_immutable.py` | immutable (number, string, bool, tuple) vs mutable (list, dict, set) via `id()` |
| `3_numbers.py` | `/` vs `//`, complex numbers |
| `4_strings.py` | concatenation, f-strings, triple-quoted, `len`, indexing, slicing, string methods |
| `5_truthy_falsy.py` | which values are falsy, which are truthy, `if` on a value directly |
| `6_conditionals.py` | `if` / `elif` / `else`, ternary operator |
| `7_loops.py` | `for` with `range`, looping a string and a list, `while` |
| `8_methods.py` | functions, positional & keyword arguments, defaults, `*args`, `**kwargs`, multiple returns, scope (`global`, `nonlocal`) |

## Running

```powershell
.venv\Scripts\Activate.ps1
python 4_strings.py
```

`1_basics.py` prompts for a number. To run it without typing: `echo 5 | python 1_basics.py`.
