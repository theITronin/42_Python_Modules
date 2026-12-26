*This project has been created as part of the 42 curriculum by dbustama*

# 🐍 Python Common Core — 42 Madrid

A repository bringing together the Python modules from the **42 Madrid Common Core**, covering everything from basic syntax and object-oriented programming to Pydantic data validation, abstract architecture, and functional programming.

---

## 🗺️ Quick Navigation

| Module | Title | Main Topic |
| :--- | :--- | :--- |
| **[Py_Mod_00](./Py_Mod_00)** | Growing Code | Basic syntax, functions, loops, and type hints |
| **[Py_Mod_01](./Py_Mod_01)** | Code Cultivation | Object-Oriented Programming (OOP) and inheritance |
| **[Py_Mod_02](./Py_Mod_02)** | Garden Guardian | Exception handling and custom errors |
| **[Py_Mod_03](./Py_Mod_03)** | Data Quest | Data structures, generators, and comprehensions |
| **[Py_Mod_04](./Py_Mod_04)** | Data Archivist | File operations, streams, and context managers |
| **[Py_Mod_05bis](./Py_Mod_05bis)** | The Codex | Virtual environments, packages, `.env`, and imports |
| **[Py_Mod_06bis](./Py_Mod_06bis)** | Code Nexus | Abstract classes (`ABC`), `Protocol`, and design patterns |
| **[Py_Mod_09](./Py_Mod_09)** | Cosmic Data | Model validation with Pydantic v2 |
| **[Py_Mod_10](./Py_Mod_10)** | FuncMage | Functional programming, closures, `functools`, and decorators |

---

## 📚 Module Overview

### [Py_Mod_00 — Growing Code](./Py_Mod_00)
Python fundamentals through community garden data: I/O, variables, conditionals, iterative and recursive loops, and introductory type annotations.
* **Exercises:** `ex0` (`ft_hello_garden.py`) to `ex7` (`ft_seed_inventory.py`).

### [Py_Mod_01 — Code Cultivation](./Py_Mod_01)
Introduction to **Object-Oriented Programming (OOP)**: entry points with `if __name__ == "__main__":`, classes, attributes, encapsulation, data validation, inheritance (`super()`), static and class methods, and nested classes.
* **Exercises:** `ex0` (`ft_garden_intro.py`) to `ex6` (`ft_garden_analytics.py`).

### [Py_Mod_02 — Garden Guardian](./Py_Mod_02)
Fault-tolerant code design through exception handling (`try` / `except` / `finally` / `raise`), catching multiple error types, and custom exception hierarchies (`GardenError`, `PlantError`, `WaterError`).
* **Exercises:** `ex0` (`ft_first_exception.py`) to `ex4` (`ft_finally_block.py`).

### [Py_Mod_03 — Data Quest](./Py_Mod_03)
Data structures applied to game analytics: lists (`sys.argv`), tuples, sets, dictionaries, generators (`yield`), and list/dict comprehensions.
* **Exercises:** `ex0` (`ft_command_quest.py`) to `ex6` (`ft_data_alchemist.py`).

### [Py_Mod_04 — Data Archivist](./Py_Mod_04)
File operations and data preservation: reading and writing files, managing standard streams (`stdin`, `stdout`, `stderr`), and safe resource handling with context managers (`with`).
* **Exercises:** `ex0` (`ft_ancient_text.py`) to `ex3` (`ft_vault_security.py`).

### [Py_Mod_05bis — The Codex](./Py_Mod_05bis)
Virtual environments (`venv`), dependency management (`pip` / `requirements.txt` and `Poetry` / `pyproject.toml`), environment variables (`.env` / `python-dotenv`), package initialization (`__init__.py`), absolute vs. relative imports, and circular dependencies.
* **Structure:** `ex0/`, `ex1/`, and the `alchemy/` package (`elements`, `potions`, `transmutation`, `grimoire`).

### [Py_Mod_06bis — Code Nexus](./Py_Mod_06bis)
Abstract architecture and design patterns: abstract base classes (`ABC`), polymorphism, structural typing (`Protocol`), Abstract Factory, decoupled capabilities, and the Strategy pattern.
* **Structure:** `data_processor.py`, `data_stream.py`, `data_pipeline.py`, `ex3/` and `ex4/` packages, `battle.py`, `capacitor.py`, and `tournament.py`.

### [Py_Mod_09 — Cosmic Data](./Py_Mod_09)
Data validation with **Pydantic v2**: models with `BaseModel` and `Field`, custom business rules with `@model_validator(mode='after')`, enums, and nested models.
* **Exercises:** `ex0` (`space_station.py`), `ex1` (`alien_contact.py`), and `ex2` (`space_crew.py`).

### [Py_Mod_10 — FuncMage](./Py_Mod_10)
**Functional programming** techniques: anonymous functions (`lambda`), higher-order functions, closures and lexical scoping (`nonlocal`), `functools` utilities (`reduce`, `partial`, `lru_cache`, `singledispatch`), custom decorators, and `@staticmethod`.
* **Exercises:** `ex0` (`lambda_spells.py`) to `ex4` (`decorator_mastery.py`).

---

## 🛠️ Requirements & Standards

All modules follow:
* **Python 3.10+**
* Code style checked with **flake8**
* Static typing checked with **mypy**
