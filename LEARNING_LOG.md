# Learning Log

A chronological record of the Python Backend learning journey.

## Session 01 — Python Fundamentals

**Status:** Completed

### Topics studied

- Variables and naming variables
- Basic data types: `str`, `int`, `float`, `bool`
- Console input and output: `input()`, `print()`
- Type conversion with `int()`
- Arithmetic operators
- Comparisons: `==`, `!=`, `>`, `<`, `>=`, `<=`
- Conditional statements: `if`, `elif`, `else`
- Logical operators: `and`, `or`, `not`
- Nested conditional statements
- `while` loops and counters
- `for` loops
- `range()` with start, stop, and step

### Practical exercises completed

1. Developer profile using variables and basic data types.
2. User greeting using `input()`.
3. Age calculator that calculates the user's age in five years.
4. Grade checker with four result ranges.
5. Age-based access check with invalid-age validation.
6. Console login example with Admin and User roles.
7. Multiplication table generated with a `while` loop.
8. Number guessing game with hints and an attempt counter.
9. Even numbers from 2 to 20 using `for` and `range()`.
10. Multiplication table generated with a `for` loop.

## Session 02 — Python Collections

**Status:** Completed

### Topics studied

#### Lists

- Lists (`list`) and zero-based indexing
- Reading and updating list elements
- Adding elements with `append()` and `insert()`
- Removing elements with `remove()` and `pop()`
- Counting elements with `len()`
- Checking membership with `in`
- Iterating and filtering with `for` and `if`
- Sorting with `sort()` and reversing with `reverse()`
- Preserving order and duplicate values when required

#### Tuples

- Tuple syntax and ordered elements
- Indexing, `len()`, membership checks, and iteration
- Immutability: tuple elements cannot be reassigned; reassignment test produced the expected `TypeError`

#### Sets

- Creating a set and automatic removal of duplicate values
- Adding elements with `add()`
- Removing elements with `remove()`
- Membership checks with `in`
- Counting with `len()`
- Iterating with `for`
- Set order is not guaranteed
- Set union, intersection, and difference for comparing collections

#### Dictionaries

- Key-value pairs and accessing values by key
- Adding and updating entries
- Deleting entries
- Checking whether a key exists
- Iterating over key-value pairs with `items()`
- Counting entries with `len()`
- Independent dictionary exercise completed after a guided introduction

### Practical exercises completed

11. Games collection: create a list, access elements, add and remove a game, count elements, and print every item with a `for` loop.
12. Game library: update, add, and remove games; search for a game with `in`; count and display all games.
13. Game filter: display only game names longer than five characters using a `for` loop and an `if` condition.
14. Game manager: insert an item, remove and capture an item with `pop()`, sort the list, and reverse its order.
15. Playlist manager: combine list operations in one console program.
16. Game configuration tuple: access tuple values and verify immutability by attempting to reassign an element.
17. Unique game library: demonstrate duplicate removal, add and remove set elements, search with `in`, count with `len()`, and iterate over the set.
18. Game library comparison: combine two sets, find shared games, and identify games unique to the PC set.
19. Collection challenge: independently choose a list to preserve duplicate games, process account settings as a collection, and use set comparison to find shared, combined, and one-sided game libraries.
20. Account manager: first practical with a dictionary; read, update, add, delete, check a key, iterate over key-value pairs, and count entries. Completed with syntax references.
21. Game server config: independently read, update, add, and delete dictionary entries; check key membership, iterate over all key-value pairs, and count entries. The learner corrected an unpacking error after testing the loop.
22. Collections final: combine a list, dictionary, tuple, and set in one program; complete the required updates, membership checks, iteration, and counts; explain why each structure fits its task.

### Tools used

- Python 3.13.3
- Git 2.54.0
- Visual Studio Code 1.150.0
- GitHub

### What I learned from debugging

- `input()` returns a string, even when the user enters digits.
- `int()` converts suitable numeric text into an integer.
- `and` requires both conditions to be true; `or` requires at least one.
- A missing comparison can make a condition behave differently than intended.
- A `while` loop needs an update to its counter to avoid running forever.
- A value used in a `while` condition must be updated when another iteration is needed.
- An attempt counter can track every guess, including the first one.
- `range(start, stop, step)` generates a sequence and excludes the stop value.
- A `for` loop can repeat an operation over a fixed sequence of values.
- A list stores multiple values in one variable; indexing starts at zero.
- A `for` loop can iterate directly over the items in a list.
- The `in` operator checks whether a value exists in a collection.
- `len(collection)` counts elements, while `len(item)` can count characters in a string.
- An `if` statement inside a `for` loop can filter which items are displayed.
- `insert(index, value)` inserts a list item at a position.
- `pop(index)` removes and returns a list item at that position.
- `sort()` sorts a list in place; `reverse()` reverses its current order in place.
- Set union combines unique values from both sets; intersection finds shared values; difference keeps values present only in the left set.
- When a task lists the exact methods to use, the implementation is guided; later exercises assess independent method selection.
- Sets automatically discard duplicate values.
- A set does not guarantee a stable display order, so do not rely on the order of its elements.
- Choose a list when order and repeated values must be preserved; choose a set when uniqueness is required.
- A collection can make it possible to process several related values with one loop instead of separate code for each value.
- A dictionary stores values under named keys; use the actual boolean value `True` or `False`, not quoted strings, when a flag is required.
- A non-empty string such as `"False"` is truthy; converting text with `bool()` does not parse the word as a boolean literal.
- Iterating directly over dictionary keys and unpacking two loop variables causes an unpacking error; use the dictionary's key-value item pairs when both are needed.
- Slicing uses `start:stop:step`; the stop index is excluded.
- Choose collection types based on required behavior: order and duplicates, immutability, uniqueness, or named key-value access.

### Block result

Block 02 — Python Collections is completed. The learner practiced all four collection types and passed a final mixed task that required selecting the correct type for each part.

### Next session

- Block 03 — Functions and Modules


## Session 03 — Functions and Modules (24 December 2026)

**Status:** In progress

- Adaptive refresher: five of five concept questions correct; completed an unnumbered filtering and summing exercise after an analogous example and a hint for the total. Explained why the sum is calculated after collecting values. Numbered exercise count unaffected by the refresher.
- Exercise 23 — Game Server Menu: defined a reusable function with `def` and invoked it twice. Met all requirements in static review after the introductory example.
- Exercise 24 — Player Profile: initially tried treating parameter names as callable functions; after feedback, passed arguments directly in the correct order. Python execution on the learner's PC succeeded and printed both expected profiles. Completed with guidance.
- Exercise 25 — Game Shop Total: returned the calculated product from the function, stored the result, and displayed it outside the function. Actual PC execution produced the expected 360 and 350. No correction needed.
- Exercise 26 — Player Wallet: completed after the explanation of the difference between a local variable and the value returned by a function. Used two local `result` variables, returned their values and reassigned `balance` twice. Actual PC execution returned the expected final balance 350. Completed with guidance.
- Scope checkpoint: initially predicted that calling a function without assigning its return value would change the outer balance. After explanation, correctly predicted `500 600` when the returned value is stored in `new_balance` instead. Completed with guidance; revisit briefly next session.
- Session ended at the learner's request due to fatigue. Completed exercises 23–26, total 26, and the unnumbered review. Next: imports and modules.


## Session 03 continued — Modules (27 December 2026)

- Exercise 27 — Wallet Modules: independently split the wallet functions into a separate module, imported them, accepted integer input and assigned the return values. PC runtime checks passed (500→350, 1000→850, 150→0), plus both function assertions. All requirements met. Total: 27. Next: standard library basics.

- Exercise 28 — Guess the Number: used the standard-library `random` module in a game function. Needed a reminder about `while True`, counting the successful attempt, and `break`; independently corrected those issues. Three actual runtime scenarios (3, 1, and 2 guesses) passed. Total 28. Next: refactor into reusable functions and Block 03 final.
