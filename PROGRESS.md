# Learning Progress

This file is the current snapshot of the Python Backend learning journey. It is updated after completed practical work and block reviews.

## Current position

- **Current block:** 03 — Functions and Modules
- **Previous block:** 02 — Python Collections (completed)
- **Completed practical exercises:** 28
- **Next topic:** Refactor a longer program into reusable functions

## Completed blocks

### 01 — Python Fundamentals

**Status:** Completed

Covered variables, basic data types, console input/output, type conversion, arithmetic, comparisons, conditions, logical operators, nested conditions, `while`, `for`, and `range()`.

Exercises: 01–10.

### 02 — Python Collections

**Status:** Completed

#### Lists

- Creating lists and accessing elements by index
- Updating, adding, and removing values
- Counting, membership checks, iteration, and filtering
- Inserting, popping, sorting, and reversing
- Preserving duplicate entries when required

#### Tuples

- Ordered collection concept
- Indexing, length, membership, and iteration
- Immutability verified by attempting reassignment and observing `TypeError`

#### Sets

- Unique values and automatic duplicate removal
- Adding and removing elements
- Membership checks, counting, and iteration
- Union, intersection, and difference between sets
- Set order is not guaranteed

#### Dictionaries

- Key-value pairs
- Reading, adding, updating, and deleting entries
- Membership checks for keys
- Iteration over key-value pairs
- Counting entries

Exercises completed: 11–22. Exercise 20 used syntax references during the introduction to dictionaries; exercise 21 tested independent dictionary operations; exercise 22 combined all four collection types in one final program.

## Observed strengths

- Can combine input, conditions, loops, and collections in small console programs.
- Can use common list methods to update, remove, sort, and reverse data.
- Can use values returned by methods such as `pop()`.
- Can select a list when repeated values and order must be preserved.
- Understands tuple immutability and basic indexing/slicing.
- Can use sets to maintain unique values and compare collections.
- Can independently write common dictionary operations after a guided introduction.
- Can diagnose and correct an unpacking error while working with dictionary iteration.
- Can select between list, tuple, set, and dictionary based on the requirements of a small program.
- Uses terminal output to verify behavior and correct mistakes.

## Topics to reinforce over time

- Recall dictionary syntax without copying an example.
- Distinguish a collection variable from the individual item used in a loop.
- Distinguish the length of a collection from the length of one string.
- Read comparison boundaries carefully, such as `> 5` versus `> 4`.
- Remember that string membership checks are case-sensitive unless the input is normalized.
- Remember that list methods such as `sort()` modify the existing list.
- Remember that sets are unordered and should not be treated like index-based lists.

These are normal practice points. Revisit them when useful.

## How progress is evaluated

A block is not considered complete merely because examples have been copied. The learner should be able to:

1. Explain the main idea in their own words.
2. Write a small solution with limited or no hints.
3. Test normal and edge-case inputs.
4. Find and correct a simple mistake.

The amount of extra practice is adjusted to demonstrated understanding. Strong results lead to harder tasks; recurring mistakes lead to focused reinforcement.

## Previous block’s final exercise

**Exercise 22 — Collections Final**

Completed a single program combining:
- A list for a game library that preserves order and duplicates.
- A dictionary for account fields that are accessed by key.
- A tuple for the fixed supported-platform collection.
- A set for unique game tags.

The learner completed all four parts and explained the reason for each structure.

## Function definition checkpoint

**Exercise 23 — Game Server Menu**

The learner defined `show_menu()` with `def`, used three indented print statements and called the function twice. All requirements pass static review; no runtime test was claimed. The adaptive warm-up was passed with guided practice (five of five recall questions correct).

## Parameters and arguments checkpoint

**Exercise 24 — Player Profile**

The learner defined two parameters correctly, then corrected the function calls after an explanation of positional arguments. The final submitted code was executed on the learner's PC and printed both player profiles with the correct levels. Counted as completed with guidance.

## Return values checkpoint

**Exercise 25 — Game Shop Total**

The learner independently wrote `calculate_total(price, quantity)` following the return-value example, returned the product, assigned the results outside the function, and printed them. Actual Python execution on the PC produced 360 and 350. All requirements met.

## Scope checkpoint

**Exercise 26 — Player Wallet**

After a detailed explanation of local variables versus returned values, the learner wrote two functions with separate local `result` variables and reassigned the returned values to `balance` outside each function. Actual PC execution printed `Balance: 350`. All requirements fulfilled with guided explanation. After correcting an initial misconception, the learner correctly identified that assigning the returned value to a new variable leaves the original balance unchanged (500 and 600).

## Modules checkpoint

**Exercise 27 — Wallet Modules (27 December 2026)**

The learner created `wallet.py` with two returning functions and independently imported them into `main.py`, converted console input to an integer, and reassigned both returned values. Actual Python 3.13.3 execution on the learner's PC passed with inputs 500, 1000, and 150 (outputs 350, 850, and 0); both individual function assertions also passed. All requirements met without additional hints.

## Latest completed exercise

**Exercise 28 — Guess the Number (27 December 2026)**

The learner used `random.randint(1, 10)` once before the `while True` loop in a function. After a syntax reminder and feedback about counting the successful attempt and using `break`, they corrected both issues. Actual PC execution with controlled random values 5, 1, and 10 produced correct hints, victory and attempt counts 3, 1, and 2. All three scenarios passed; random generation occurred once per game. Completed with guidance.

## Next checkpoint

Refactor a longer program into smaller reusable functions; test normal and boundary cases before the Block 03 final.
