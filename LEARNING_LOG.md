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

**Status:** In progress

### Topics studied

- Lists (`list`)
- Zero-based indexing and negative indexes
- Reading and updating list elements
- Adding elements with `append()` and `insert()`
- Removing elements with `remove()` and `pop()`
- Getting the number of elements with `len()`
- Checking membership with `in`
- Iterating over a list with a `for` loop
- Filtering list items with an `if` condition
- Using `len()` on individual strings inside a list
- Sorting lists with `sort()`
- Reversing list order with `reverse()`

### Practical exercises completed

11. Games collection: create a list, access elements, add and remove a game, count elements, and print every item with a `for` loop.
12. Game library: update, add, and remove games; search for a game with `in`; count and display all games.
13. Game filter: display only game names longer than five characters using a `for` loop and an `if` condition.
14. Game manager: insert an item, remove and capture an item with `pop()`, sort the list, and reverse its order.
15. Playlist manager: combine `append()`, `insert()`, `pop()`, `in`, `len()`, a filtered `for` loop, and `sort()` in one console program.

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
- The `in` operator checks whether a value exists in a list.
- `len(list)` counts list items, while `len(item)` can count characters in a string.
- An `if` statement inside a `for` loop can filter which items are displayed.
- `insert(index, value)` inserts an item at a position.
- `pop(index)` removes and returns the item at that position.
- `sort()` sorts a list in place; `reverse()` reverses its current order in place.

### Next session

- Tuples
- Sets
- Dictionaries
- A collection review after the new types are introduced
