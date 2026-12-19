# 02 — Python Collections

**Status:** In progress

This block introduces Python's built-in collection types and teaches how to store, access, update, search, and process groups of values.

## Lists — core operations covered

- Creating lists
- Zero-based indexing and negative indexes
- Reading and updating elements
- Adding elements with `append()` and `insert()`
- Removing elements with `remove()` and `pop()`
- Counting elements with `len()`
- Checking membership with `in`
- Iterating through a list with `for`
- Filtering items with an `if` condition
- Sorting with `sort()`
- Reversing order with `reverse()`

## Tuples — introduced, practical check pending

- Ordered collections
- Accessing elements by index
- Tuple length and membership checks
- Iterating over a tuple
- Immutability: tuple elements cannot be reassigned

The practical verification for changing a tuple element and observing the resulting `TypeError` has not yet been completed.

## Sets — basic operations covered

- Unique values and automatic duplicate removal
- Adding elements with `add()`
- Removing elements with `remove()`
- Membership checks with `in`
- Counting elements with `len()`
- Iterating over a set with `for`
- Set iteration order is not guaranteed

### Coming next

- Tuple immutability practical check
- Set union, intersection, and difference
- Dictionaries: key-value data, lookup, insertion, updates, and deletion
- Choosing the right collection for a problem

## Exercises

| # | File | What it practices | Status |
|---:|---|---|---|
| 11 | `11_games_collection.py` | Creating a list, indexes, `append()`, `remove()`, `len()`, and iteration | Complete |
| 12 | `12_game_library.py` | Updating list elements and searching with `in` | Complete |
| 13 | `13_game_filter.py` | Filtering list items with `for`, `if`, and `len()` | Complete |
| 14 | `14_list_management.py` | Inserting, popping, sorting, and reversing list items | Complete |
| 15 | `15_playlist_manager.py` | Combining list operations in one program | Complete |
| 16 | — | Tuple immutability practical verification | Pending |
| 17 | `17_unique_game_library.py` | Unique values, add/remove, search, count, and iteration with a set | Complete |

## Run an exercise

From the repository root:

```powershell
python .\02-python-collections\17_unique_game_library.py
```

## Current learning checkpoint

The learner can work with the core list methods and has demonstrated the basic set workflow in a console exercise. Tuple immutability has been explained but still needs a hands-on check. Continue with tuple verification and more set operations before dictionaries.
