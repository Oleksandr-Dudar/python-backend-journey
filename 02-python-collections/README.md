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

## Tuples — basic concepts and immutability covered

- Ordered collections
- Accessing elements by index
- Tuple length and membership checks
- Iterating over a tuple
- Immutability: tuple elements cannot be reassigned

Immutability was verified by attempting to reassign an element and observing the expected `TypeError`.

## Sets — basic operations covered

- Unique values and automatic duplicate removal
- Adding elements with `add()`
- Removing elements with `remove()`
- Membership checks with `in`
- Counting elements with `len()`
- Iterating over a set with `for`
- Set iteration order is not guaranteed
- Combining sets with `union()`
- Finding shared values with `intersection()`
- Finding values unique to one set with `difference()`

### Coming next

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
| 16 | `16_tuple_immutability.py` | Tuple indexing, membership, iteration, and immutability | Complete |
| 17 | `17_unique_game_library.py` | Unique values, add/remove, search, count, and iteration with a set | Complete |
| 18 | `18_set_operations.py` | Union, intersection, difference, and combined set size | Complete |
| 19 | `19_collection_challenge.py` | Choosing between list and set, processing account settings, and comparing libraries | Complete |

## Run an exercise

From the repository root:

```powershell
python .\02-python-collections\19_collection_challenge.py
```

## Practice design

Tasks should describe the required outcome without naming the exact Python methods or syntax, unless the goal is to teach a new method explicitly. This keeps later exercises focused on independent problem solving.

## Current learning checkpoint

The learner has completed the core list exercises, verified tuple immutability, and demonstrated basic set operations. In the open-ended collection challenge, they independently selected a list to preserve duplicate games, used a collection to process account settings in a loop, and selected the correct set operations to compare game libraries. Next, study dictionaries.
