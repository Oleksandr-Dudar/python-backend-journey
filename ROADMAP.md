# Adaptive Python Backend Roadmap

The roadmap is a living plan. Topics can be reordered, expanded, or revisited based on practical results and review checkpoints.

## Block 01 — Python Fundamentals

**Status:** Completed

- [x] Variables and naming
- [x] Basic data types
- [x] Input and output
- [x] Type conversion and arithmetic
- [x] Comparisons and conditions
- [x] Logical operators and nested conditions
- [x] `while` loops
- [x] `for` loops and `range()`
- [x] Beginner console exercises

**Exit checkpoint:** Build small console programs using variables, conditions, and loops.

## Block 02 — Python Collections

**Status:** Completed

### Lists

- [x] Create lists and access items by index
- [x] Update, add, and remove list items
- [x] Count items with `len()`
- [x] Check membership with `in`
- [x] Iterate over a list
- [x] Filter items with a condition
- [x] Insert items with `insert()`
- [x] Remove and capture items with `pop()`
- [x] Sort and reverse lists
- [x] Combine list operations in a practical program
- [x] Preserve duplicate values when the task requires them

### Tuples

- [x] Tuple syntax and ordered elements introduced
- [x] Indexing, `len()`, membership, and iteration explained
- [x] Verify immutability by attempting to reassign an element and observing `TypeError`
- [x] Use positive and negative indexes
- [x] Understand basic slicing with start, stop, and step

### Sets

- [x] Create sets and understand unique values
- [x] Add and remove elements
- [x] Check membership and count elements
- [x] Iterate over a set
- [x] Set union, intersection, and difference
- [x] Choose the correct set operation for a comparison goal

### Dictionaries

- [x] Key-value pairs
- [x] Read, add, update, and delete entries
- [x] Iterate over keys and values
- [x] Check whether a key exists
- [x] Practice common dictionary operations without a supplied example

### Final block checkpoint

- [x] Choose the right collection for a problem
- [x] Combine lists, tuples, sets, and dictionaries in one practical task
- [x] Explain the reasons for the chosen structures

**Exit checkpoint:** Passed. The learner independently selected and used the appropriate collection types in a mixed program that read, updated, searched, and processed data.

### Adaptive review before Block 03

**Status:** Completed — 24 December 2026. Five of five concept questions correct; the learner completed the unnumbered even-level filtering and summing exercise with an analogous example and a hint for the sum, then explained why the sum is calculated after the list is populated. Completed numbered exercises remain 22.

**Review previously covered concepts:**

- [x] `range(start, stop)`: the stop value is excluded; predict and trace short loops.
- [x] `set` versus `tuple`: remove duplicate list values with `list(set(values))` when order is not important.
- [x] Dictionaries: update an existing key using `data["key"] = value`; distinguish assignment (`=`) from comparison (`==`).

**New material (not previously taught):**

- [x] Floor division (`//`) and remainder (`%`), starting with simple positive integer examples and comparing them with regular division (`/`).
- [x] Use remainder to check whether an integer is even or odd; filter and sum even numbers in a list.

**Practice checkpoint:** Passed with guided practice. Independently answered the five concept questions; applied the filter and count after a worked example and completed the sum using `sum()` after a hint. Continue to Block 03. Revisit accumulator patterns in later exercises.

## Block 03 — Functions and Modules

**Status:** In progress

- [x] Define and call functions
- [ ] Parameters and arguments
- [ ] Return values
- [ ] Scope
- [ ] Imports and modules
- [ ] Standard library basics
- [ ] Break problems into functions; test edge cases and use readable names

**Exit checkpoint:** Refactor a longer console program into small reusable functions.

## Block 04 — Files, Exceptions, and Validation

- [ ] Read and write text files
- [ ] Work with file paths
- [ ] Handle exceptions with `try` / `except`
- [ ] Validate user input
- [ ] Work with JSON

**Exit checkpoint:** Build a small application that saves and loads data safely.

## Block 05 — Object-Oriented Programming

- [ ] Classes and objects
- [ ] Attributes and methods
- [ ] Constructors
- [ ] Encapsulation
- [ ] Inheritance and composition
- [ ] When to use OOP and when not to

**Exit checkpoint:** Model a small domain with a few interacting classes.

## Block 06 — Developer Workflow and Tooling

- [ ] Virtual environments
- [ ] Install and manage packages with `pip`
- [ ] Project structure and configuration
- [ ] Debugging in VS Code
- [ ] Automated tests and `pytest`
- [ ] Type hints and code quality
- [ ] Linux and terminal basics: navigation, files, permissions, processes, environment variables
- [ ] Git and GitHub: commits, branches, merges, pull requests, and resolving simple conflicts
- [ ] Basic algorithms and data structures: searching, sorting, and time/space complexity through small Python exercises

**Exit checkpoint:** Create a clean Python project with dependencies, tests, and documentation.

## Block 07 — Databases

- [ ] Relational database concepts
- [ ] SQL fundamentals
- [ ] PostgreSQL
- [ ] Tables, primary keys, and foreign keys
- [ ] Joins and indexes
- [ ] Database design and migrations

**Exit checkpoint:** Design and query a small relational database.

## Block 08 — Web and Backend Foundations

- [ ] How the web works
- [ ] HTTP methods, status codes, and headers
- [ ] JSON and REST API principles
- [ ] Client-server architecture
- [ ] Authentication and authorization concepts
- [ ] Networking basics: DNS, TCP/IP, HTTPS, timeouts and retries
- [ ] Synchronous vs asynchronous execution, `async`/`await`, concurrency and blocking I/O

**Exit checkpoint:** Explain and design the endpoints for a small API.

## Block 09 — FastAPI

- [ ] Build routes and request handlers
- [ ] Path and query parameters
- [ ] Request and response models
- [ ] Validation
- [ ] Dependency injection
- [ ] Database integration
- [ ] Authentication
- [ ] API testing and documentation
- [ ] Async database access, transactions and pagination
- [ ] Redis basics: caching, TTLs, invalidation and when caching is useful

**Exit checkpoint:** Build a tested CRUD API backed by PostgreSQL.

## Block 10 — Production Skills and Portfolio

- [ ] Docker fundamentals
- [ ] Environment variables and secrets
- [ ] Logging and error handling
- [ ] Deployment
- [ ] Basic CI
- [ ] Security fundamentals
- [ ] Build and document portfolio projects
- [ ] Build a complete FastAPI + PostgreSQL project with authentication, validation, tests, Docker, CI and a reproducible README
- [ ] Observe and troubleshoot the deployed service using logs and health checks

**Exit checkpoint:** Deploy and explain a complete backend project.

## AI Engineering continuation (after Backend)

**Status:** Planned — begin after the ten backend blocks or when the adaptive review shows readiness. The backend block numbering and current learning progress remain unchanged. These stages are not completed skills.

### A — Python for data and applied mathematics

- [ ] NumPy arrays, shapes, vectors, matrices and vectorized operations
- [ ] Pandas data loading, cleaning, joins and summaries
- [ ] Applied linear algebra, probability, statistics and derivatives through small Python examples
- [ ] Data visualization and reproducible notebooks or scripts

**Exit checkpoint:** Clean a small dataset, explain its basic statistics and use NumPy operations with known expected outputs.

### B — Machine learning and neural networks

- [ ] Supervised vs unsupervised learning; baselines and feature preparation
- [ ] Train/validation/test splits, leakage, overfitting and appropriate evaluation metrics
- [ ] Fit and evaluate a small scikit-learn model
- [ ] PyTorch tensors, gradients, loss, optimization and a simple training loop
- [ ] Compare a trained model against a baseline and explain its limitations

**Exit checkpoint:** Train a small model on a permitted dataset, evaluate it on held-out data and document results without inflated accuracy claims.

### C — LLM applications and AI agents

- [ ] Model APIs, tokens, structured outputs, tool calling and validation
- [ ] Embeddings, similarity search, vector stores and retrieval-augmented generation (RAG)
- [ ] AI agents, tool permissions, MCP basics and reliable human handoff
- [ ] Prompt injection awareness, privacy, hallucination checks, evaluation datasets and costs

**Exit checkpoint:** Build a tested application using an LLM and RAG with traceable sources and honest fallback behavior.

### D — Training, deployment and AI portfolio

- [ ] Choose between prompting, RAG, fine-tuning and training a small model
- [ ] Fine-tune or train a small model only when the data and compute budget justify it
- [ ] Package model inference behind a FastAPI endpoint and test error handling
- [ ] Measure latency, resource use, evaluation quality and reliability; document limitations and deployment steps

**Exit checkpoint:** Deploy and explain an end-to-end AI project with reproducible tests and a documented baseline.

## Adaptive review rules

After each topic block, review practical work rather than relying only on lesson completion.

- **Strong understanding:** increase task complexity and move forward.
- **Mostly correct with small mistakes:** give targeted exercises, then continue.
- **Repeated conceptual mistakes:** revisit the explanation and use simpler practice.
- **Can solve but cannot explain:** ask for a walkthrough and a fresh variation of the task.

The roadmap is a guide, not a deadline. Practical understanding takes priority over rushing through topics.
