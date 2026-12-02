# 🐍 Python Journey: Zero to Data & AI Engineering

Personal roadmap and progress log tracking my self-paced journey from zero programming experience to professional Data Engineering and ML/LLM Engineering.

- **Target:** Python & AI Mastery (Self-Paced by Phases)
- **Methodology:** Hands-on coding, writing my own code from scratch, tracking everything via Git.

---

## 📁 Repository Structure

```text
├── Phase 0/                        # Foundations & Core Python Syntax
│   ├── Hello World.py              # First program, strings, input()
│   ├── Calculator basic.py         # Type casting (int), arithmetic
│   ├── Function basic.py           # Custom functions (def, return)
│   ├── Average.py                  # Function parameters & math
│   ├── Conversion usd to myr.py    # Constants, float formatting (:.2f)
│   ├── Double.py                   # For-loops and range()
│   ├── Age.py                      # Conditionals (if/elif/else)
│   ├── Lists.py                    # Slicing, indexing, sum(), min(), max()
│   ├── Dicts.py                    # Dictionaries & list-of-dicts
│   ├── Grade.py                    # Multi-subject grade analyzer & stats
│   ├── Number.py                   # Sentinel while-loops ("done" exit)
│   └── ValueError_FUnction.py      # Reusable input validation functions
│
├── Mini Project/                   # Capstone Projects
│   └── CLI Expense Tracker.py      # Multi-menu tracker with file I/O & group-by stats
│
├── Phase 1/                        # Flow Control, Algorithmic Logic & Defensive Input
│   ├── Camel to Snake.py           # String parsing & case conversion
│   ├── Number Guessing Game.py     # While-loops, state tracking & file-based line lookup
│   ├── Reverse Number Guesser.py   # Binary Search guessing algorithm (<= 7 tries)
│   ├── Palindrome Verifier.py      # String cleaning, slicing ([::-1]) & anagram checker
│   └── Password Security Checker.py# Multi-rule password validator & 3-attempt login guard
│
├── expenses.txt                    # Persistent data storage for Expense Tracker
├── random.txt                      # Persistent numbers pool for Number Guessing Game
├── .gitignore                      # Git hygiene (ignoring __pycache__)
├── ROADMAP.md                      # Self-paced Phase-by-Phase mastery curriculum
└── README.md                       # Progress documentation & learning notes
```

---

## 📅 Completed Projects Log

### Phase 0: Core Fundamentals & Functions
- **The Basics & Functions:** `print()`, `input()`, f-strings, type casting (`int`), functions with `def`/`return`.
- **Branching & Loops:** `if` / `elif` / `else`, assignment vs equality, `for` loops with `range()`, float format `:.2f`.
- **Data Structures (Lists & Dictionaries):** Indexing, `.append()`, slicing, `sum()`, `max()`, `min()`, `len()`, dictionary lookups and nested collections (`Grade.py`).
- **Defensive Coding & Error Handling:** `while True`, sentinel values, `try` / `except ValueError`.
- **Capstone Project (CLI Expense Tracker):** Multi-level menu, file I/O (`"a"`, `"r"`), text parsing (`.strip()`, `.split()`), category aggregation (`dict[cat] += num`), analytics summary, Git integration.

### Phase 1: Flow Control, Algorithmic Logic & Defensive Input
- **Camel to Snake (`Camel to Snake.py`):** Iterating string streams (`for char in text:`), checking uppercase (`char.isupper()`), string transformations (`char.lower()`), modular entry point (`if __name__ == "__main__":`).
- **Number Guessing Game (`Number Guessing Game.py`):** Indefinite `while True:` loop, state tracking (attempts counter), `random.randint()`, reading and writing numbers with file-based line indexing.
- **Reverse Number Guesser (`Reverse Number Guesser.py`):** Binary Search algorithm using `low`, `high`, and floor division `//` to guess any number 1–100 in $\le 7$ tries.
- **Palindrome & Anagram Verifier (`Palindrome Verifier.py`):** Filtering punctuation/spaces with `.isalnum()`, reversing with `[::-1]`, and verifying anagrams with `sorted()`.
- **Password Security Checker & Retry Guard (`Password Security Checker.py`):** Multi-rule strength validation using boolean flags (`.isdigit()`, `.islower()`, `.isupper()`, `in`), reporting all missing rules, file persistence, and a 3-attempt login lockout guard.

---

## 💡 Key Engineering Lessons Learned
1. **Lists vs. Dictionaries:** Lists are ordered collections indexed by numeric position `[0]`; Dictionaries are key-value mappings accessed by label `["type"]`.
2. **Functions vs. Methods:** Standalone functions (`len()`, `sum()`, `print()`) take data as arguments; Methods (`list.append()`, `str.split()`) belong to specific objects and use the dot `.` operator.
3. **Guard Clauses / Early Returns:** Returning early from a function eliminates the need for deeply nested `else` statements.
4. **Data Aggregation:** Dictionaries are the fundamental data structure for group-by operations before graduating to SQL or Pandas.
5. **Git Workflow:** `git add` stages changes without duplicating files, `git commit` records snapshots, and `git push` syncs with GitHub.
