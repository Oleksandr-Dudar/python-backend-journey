# Learning Progress

This file is the current snapshot of the Python Backend learning journey. It is updated after completed practical work and block reviews.

## Current position

- **Current block:** 02 — Python Collections
- **Current subtopic:** Lists, tuples, and basic sets covered
- **Completed practical exercises:** 19
- **Next topics:** Dictionaries, then mixed-collection practice

Exercises 16–19 are complete. Tuple immutability was verified through the expected `TypeError` when attempting item assignment. Exercise 19 also checked independent selection of suitable collection types and set operations.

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

## Observed strengths

- Can combine input, conditions, loops, and collections in small console programs.
- Can use common list methods to update, remove, sort, and reverse data.
- Can use values returned by methods such as `pop()`.
- Can combine several known operations in a single program.
- Can use feedback to locate and correct logic mistakes.
- Tests code in the terminal and checks the actual output.
- Can select a list when repeated values must remain and sets when unique values are needed.
- Can choose the appropriate set comparison based on the desired result.

## Topics to reinforce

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

**Exercise 19 — Collections Challenge**

Selected a list to preserve duplicate games, grouped account settings into one collection for iteration and membership checking, and correctly used set intersection, union, and difference to compare game libraries. The learner explained the reasons for these choices.

## Next checkpoint

Study dictionaries, then complete a mixed task that requires choosing among lists, tuples, sets, and dictionaries without being told which structure to use.
