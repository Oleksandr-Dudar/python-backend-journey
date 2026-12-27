# Python Backend Journey

A hands-on learning repository documenting my progress from Python fundamentals toward backend development.

Each exercise is written while learning a topic, reviewed, and added after it works.

## Current status

- **Current block:** 03 — Functions and Modules
- **Completed practical exercises:** 28
- **Completed blocks:** 01 — Python Fundamentals; 02 — Python Collections
- **Current focus:** Functions — reusable functions and final checkpoint
- **Environment:** Python 3.13, Git, Visual Studio Code, Windows 11

See [PROGRESS.md](PROGRESS.md) for the current learning status and [ROADMAP.md](ROADMAP.md) for the adaptive study plan.

## Repository structure

```text
python-backend-journey/
├── 01-python-fundamentals/
│   ├── README.md
│   ├── 01_variables.py
│   ├── 02_input_output.py
│   ├── 03_age_calculator.py
│   ├── 04_grade_checker.py
│   ├── 05_age_access.py
│   ├── 06_login_system.py
│   ├── 07_multiplication_table.py
│   ├── 08_number_guessing_game.py
│   ├── 09_even_numbers.py
│   └── 10_multiplication_table_for.py
├── 02-python-collections/
│   ├── README.md
│   ├── 11_games_collection.py
│   ├── 12_game_library.py
│   ├── 13_game_filter.py
│   ├── 14_list_management.py
│   ├── 15_playlist_manager.py
│   ├── 16_tuple_immutability.py
│   ├── 17_unique_game_library.py
│   ├── 18_set_operations.py
│   ├── 19_collection_challenge.py
│   ├── 20_account_manager.py
│   ├── 21_game_server_config.py
│   └── 22_collections_final.py
├── 03-functions-and-modules/
│   ├── README.md
│   ├── 23_game_server_menu.py
│   ├── 24_player_profile.py
│   ├── 25_game_shop_total.py
│   ├── 26_player_wallet.py
│   ├── 27_wallet_modules/
│   └── 28_guess_the_number.py
├── .gitignore
├── LEARNING_LOG.md
├── PROGRESS.md
├── ROADMAP.md
├── README.md
└── main.py
```

## Learning blocks

| Block | Topics | Status |
|---|---|---|
| [01 — Python Fundamentals](01-python-fundamentals/README.md) | Variables, types, input/output, conditions, loops | Completed |
| [02 — Python Collections](02-python-collections/README.md) | Lists, tuples, sets, dictionaries | Completed |
| [03 — Functions and Modules](03-functions-and-modules/README.md) | Functions, parameters, return values, imports | In progress |
| 04 — Files and Errors | File handling, exceptions, validation | Planned |
| 05 — Object-Oriented Programming | Classes, objects, methods, composition | Planned |
| 06 — Developer Workflow | Virtual environments, packages, testing, type hints, Linux, Git, algorithms | Planned |
| 07 — Databases | SQL, PostgreSQL, relational data | Planned |
| 08 — Web and Backend Foundations | HTTP, REST, networking, authentication, async/await | Planned |
| 09 — FastAPI | CRUD, PostgreSQL, validation, authentication, Redis, API tests | Planned |
| 10 — Production Skills and Portfolio | Docker, CI, deployment, tested backend project | Planned |

After the ten Backend blocks, a separate [AI Engineering continuation](ROADMAP.md#ai-engineering-continuation-after-backend) covers data and applied mathematics, ML/PyTorch, LLMs/RAG/agents, training and deployment. These topics are planned, not already mastered.

The roadmap is adaptive: the next topic and amount of practice depend on demonstrated understanding, not only on the number of lessons completed.

## Run an exercise

From the repository root, run a file with Python:

```powershell
python .\01-python-fundamentals\03_age_calculator.py
python .\02-python-collections\22_collections_final.py
```

You can also open an exercise in Visual Studio Code and run it in the integrated terminal.

The root-level `main.py` is a scratch file. The numbered exercises inside learning-block folders are the organized curriculum. Exercises 11–22 have been completed as practice. Exercise 20 used syntax references while introducing dictionaries; exercise 21 tested dictionary operations independently; exercise 22 was the final mixed-collection challenge. The tuple immutability exercise was verified by attempting to reassign a tuple element and observing the expected `TypeError`.

## Progress and learning history

- [Progress overview](PROGRESS.md) — current level, completed work, and topics to reinforce.
- [Learning roadmap](ROADMAP.md) — planned blocks and completion criteria.
- [Learning log](LEARNING_LOG.md) — chronological record of topics, exercises, and debugging lessons.

## Repository notes

This is a learning repository, not a production backend application. Early exercises intentionally use simple console input and hard-coded values so that each Python concept can be understood separately. Security-sensitive examples, such as the beginner login exercise, are educational only and are not suitable for real authentication.
