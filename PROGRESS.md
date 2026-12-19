# Learning Progress

This file is the current snapshot of the Python Backend learning journey. It is updated after completed practical work and block reviews.

## Current position

- **Current block:** 02 — Python Collections
- **Current subtopic:** Lists, tuples, sets, and introductory dictionary operations
- **Completed practical exercises:** 21
- **Next step:** Final mixed-collection checkpoint

Exercises 16–21 are complete as practice. Exercise 20 introduced dictionary operations and was completed with syntax references. Exercise 21 demonstrated independent use of dictionary operations, including fixing an unpacking error after running the code.

## Completed blocks

### 01 — Python Fundamentals

**Status:** Completed

Covered variables, basic data types, console input/output, type conversion, arithmetic, comparisons, conditions, logical operators, nested conditions, `while`, `for`, and `range()`.

Exercises: 01–10.

### 02 — Python Collections

**Status:** In progress

#### Lists — core operations covered

- Creating lists and accessing elements by index
- Updating values by index
- Adding and removing elements
- Counting elements and checking membership
- Iterating and filtering
- Inserting, popping, sorting, and reversing
- Combining list operations in a playlist program
- Preserving duplicate entries when required

Exercises completed: 11–15 and 19.

#### Tuples — introduction covered

- Ordered collection concept
- Indexing, length, membership, and iteration explained
- Immutability verified by attempting reassignment and observing `TypeError`

Exercise completed: 16.

#### Sets — basic operations practiced

- Duplicate removal
- Adding and removing elements
- Membership checks
- Counting and iteration
- Set order is not guaranteed
- Union, intersection, and difference between sets

Exercises completed: 17–19.

#### Dictionaries — introductory and core operations practiced

- Key-value pairs
- Read, add, update, and delete entries
- Membership checks for keys
- Iteration over key-value pairs
- Counting entries
- Independent use of these operations in a server configuration task

Exercises completed: 20–21. Exercise 20 used syntax references; exercise 21 was completed without a supplied code example.

## Observed strengths

- Can combine input, conditions, loops, and collections in small console programs.
- Can use common list methods to update, remove, sort, and reverse data.
- Can use values returned by methods such as `pop()`.
- Can combine several known operations in a single program.
- Can use feedback to locate and correct logic mistakes.
- Tests code in the terminal and checks the actual output.
- Can select a list when repeated values must remain and sets when unique values are needed.
- Can choose the appropriate set comparison based on the desired result.
- Can independently write common dictionary operations after an introductory guided exercise.
- Can diagnose and correct an unpacking error while working with dictionary iteration.

## Topics to reinforce

- Selecting the right collection for a problem without being told which type to use.
- Recall dictionary syntax without copying an example.
- Use native boolean values `True` and `False`, rather than quoted strings.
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

## Latest completed exercise

**Exercise 21 — Game Server Config**

Independently created and modified a dictionary, checked for a key, iterated over key-value pairs, and counted the final entries. The learner initially encountered an unpacking error while iterating, then corrected the loop and confirmed the expected output.

## Next checkpoint

Complete one mixed task requiring the learner to choose among lists, tuples, sets, and dictionaries without being told which structure to use.
