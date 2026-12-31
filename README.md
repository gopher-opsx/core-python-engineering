# Core Python Engineering

Modern Python Engineering: From Fundamentals to Professional Programming.

## Overview

This repository contains practical source-code examples, exercises, debugging demonstrations and application implementations for the Modern Python Engineering course.

## Development Environment

- Python 3.14
- uv
- Visual Studio Code
- Python Debugger
- Git

## What you will learn

Follow a value from input to output, explain a failure using runtime evidence and choose suitable functions, collections and classes. Build and test a small reporting application that validates data, stores totals in SQLite and runs as an installed command.

## Teaching Methodology

```text
UNDERSTAND THE CONCEPT
          |
          v
EXAMINE SOURCE CODE
          |
          v
EXECUTE THE PROGRAM
          |
          v
FOLLOW EXECUTION WITH DEBUGGER
          |
          v
UNDERSTAND RUNTIME BEHAVIOR
          |
          v
APPLY ENGINEERING KNOWLEDGE
```

## Project Setup

Use the student repository root in Windows PowerShell, Linux or macOS unless a guide specifies another directory. The default lessons group installs Pydantic and HTTPX alongside development tools. The course workspace is unpackaged. The standalone capstone declares its own runtime dependencies.

Install the required Python runtime and synchronize the project environment:

```powershell
uv python install 3.14.7
uv sync --locked
```

An existing compatible Python installation may also be used.

Verify the environment:

```powershell
uv run --locked python --version
```

## Course Curriculum

| Section | Topic |
|---|---|
| 01 | Python Architecture and Development Environment |
| 02 | Python Objects, Data Types and Operators |
| 03 | Collections and Control Flow |
| 04 | Functions and Functional Programming |
| 05 | Modules, Packages and Dependency Management |
| 06 | Object-Oriented Python |
| 07 | Advanced Python Language Features |
| 08 | Type Safety, Exception Handling and Debugging |
| 09 | Standard Library and External Integrations |
| 10 | Professional Python Engineering and Capstone |

## Capstone Project

Python Data Processing and Reporting Engine.

Follow the [capstone brief](capstone/README.md) after Section 10. Three local formats feed one validation and reporting engine. The HTTP fixture runs without a live service.

## Author

Saqib Butt

## Project Status

Active development.

All ten sections are available here. Start with [the receipt investigation](sections/01-python-environment/guide-001.md). Current guides and exercises belong to this development tree. Earlier lesson tags can contain only the original examples.

---

**Explain the concept. Show the code. Execute it. Debug it. Prove how it works. Move forward.**
## First run and debugger

Open this repository folder in VS Code. Install the Python and Python Debugger extensions. Run Python: Select Interpreter and choose the interpreter in .venv. On Windows it is .venv/Scripts/python.exe. On Linux and macOS it is .venv/bin/python. Commands in this README start in this folder and work in PowerShell and POSIX shells without activating the environment.

    uv run --locked python sections/01-python-environment/001-introduction-to-python.py

Expect a total of 330.00. Open that Python file and choose Python: Debug Current File. Break at the addition inside calculate_total. Press F5, continue past the initial stop and inspect subtotal and tax before stepping over the addition. A watch executes Python. Avoid calling functions that could write, change data or consume a stream.

## Working through a section

1. Use the numbered guide below. Predict the output and run the prepared file before exploring the longer example.
2. Open the assignment and keep the supplied function signature unless asked to change it. Edit only the starter. Run the guide’s student command from the indicated directory. A deliberate failure before editing is expected.
3. Compare your result with the criteria. Test an edge case, then open the solution and its explanation. The general test suite checks references. A green suite says nothing about your own starter.
4. At the section project, follow the brief, trace the sample, implement your part and run its student check. Read the reference only after your own attempt. The reporting engine is the tenth project.

## Troubleshooting

If uv is missing, install it with the [uv installation instructions](https://docs.astral.sh/uv/getting-started/installation/) and reopen the terminal. If imports fail, check the folder contains pyproject.toml and uv.lock, repeat the locked sync and select the same .venv in VS Code. If a stop is skipped, keep the target Python file active, clear unrelated breakpoints and check which branch your input reaches. For a failed check, compare the final assertion with the first differing value. Lesson 056 has a deliberately failing receipt example outside normal discovery.

## Verify the prepared examples

Use Python 3.14.7, uv on PATH and Node.js for the Pyright wrapper. From this repository root run the following commands.

```sh
uv sync --locked
uv run --locked pytest -q
uv run --locked ruff check sections tests capstone
uv run --locked ruff format --check sections tests capstone
uv run --locked python tests/check_types.py
```

Demonstration checks launch fresh interpreters. Assignment checks exercise reference implementations separately. Compare relationships rather than absolute paths or object IDs. Lesson 004 needs permission to invoke uv --version.

Ruff checks imports, syntax and Pyflakes rules at 88 columns. The narrow exceptions in pyproject.toml preserve literal brace escaping (008), comparison with False (009), deliberate unbound locals (022) and lambda demonstrations (023).

Run uv run --locked pyright for raw diagnostics. The CI checker prints the reviewed findings and compares filename, line and rule against tests/pyright-baseline.txt. Invalid calls, tuple mutation, key equivalence and scope errors are deliberate experiments. Collection inference in 013 and 014 and partial placeholders in 024 also produce diagnostics. Investigate changed findings before manually updating the baseline. A match does not mean the examples are type-clean.


## Practice independently

Use the current development tree for the following guides and activities. Older lesson tags preserve the original demonstrations. Predict the output first, run the example, then inspect one change in the debugger. Each coding task has a student check and a separate reference check. The regular suite verifies the references while leaving your unfinished work alone.

### 01 Python Architecture and Development Environment

- [001 Introduction to Python and the Course](sections/01-python-environment/guide-001.md)
- [002 How Python Executes Code](sections/01-python-environment/guide-002.md) | [Assignment](sections/01-python-environment/assignments/002/README.md)
- [003 Installing Python and Configuring VS Code](sections/01-python-environment/guide-003.md) | [Assignment](sections/01-python-environment/assignments/003/README.md)
- [004 Modern Python Project Management with uv](sections/01-python-environment/guide-004.md) | [Assignment](sections/01-python-environment/assignments/004/README.md)
- [005 Creating and Running Our First Python Project](sections/01-python-environment/guide-005.md) | [Assignment](sections/01-python-environment/assignments/005/README.md)
- [Section project](sections/01-python-environment/project/README.md)

### 02 Python Objects, Data Types and Operators

- [006 Variables, Names and Object References](sections/02-objects-types-operators/guide-006.md) | [Assignment](sections/02-objects-types-operators/assignments/006/README.md)
- [007 Numeric Types and Arithmetic](sections/02-objects-types-operators/guide-007.md) | [Assignment](sections/02-objects-types-operators/assignments/007/README.md)
- [008 Strings and Modern String Formatting](sections/02-objects-types-operators/guide-008.md) | [Assignment](sections/02-objects-types-operators/assignments/008/README.md)
- [009 Boolean Values, None and Truthiness](sections/02-objects-types-operators/guide-009.md) | [Assignment](sections/02-objects-types-operators/assignments/009/README.md)
- [010 Python Operators and Expressions](sections/02-objects-types-operators/guide-010.md) | [Assignment](sections/02-objects-types-operators/assignments/010/README.md)
- [011 Mutable and Immutable Objects](sections/02-objects-types-operators/guide-011.md) | [Assignment](sections/02-objects-types-operators/assignments/011/README.md)
- [012 Type Conversion, Bytes and Encoding](sections/02-objects-types-operators/guide-012.md) | [Assignment](sections/02-objects-types-operators/assignments/012/README.md)
- [Section project](sections/02-objects-types-operators/project/README.md)

### 03 Collections and Control Flow

- [013 Lists and List Operations](sections/03-collections-control-flow/guide-013.md) | [Assignment](sections/03-collections-control-flow/assignments/013/README.md)
- [014 Tuples and Sequence Unpacking](sections/03-collections-control-flow/guide-014.md) | [Assignment](sections/03-collections-control-flow/assignments/014/README.md)
- [015 Dictionaries and Mapping Operations](sections/03-collections-control-flow/guide-015.md) | [Assignment](sections/03-collections-control-flow/assignments/015/README.md)
- [016 Sets and Frozen Sets](sections/03-collections-control-flow/guide-016.md) | [Assignment](sections/03-collections-control-flow/assignments/016/README.md)
- [017 Conditional Statements and Pattern Matching](sections/03-collections-control-flow/guide-017.md) | [Assignment](sections/03-collections-control-flow/assignments/017/README.md)
- [018 Loops and Iteration Techniques](sections/03-collections-control-flow/guide-018.md) | [Assignment](sections/03-collections-control-flow/assignments/018/README.md)
- [019 Comprehensions and Collection Processing](sections/03-collections-control-flow/guide-019.md) | [Assignment](sections/03-collections-control-flow/assignments/019/README.md)
- [Section project](sections/03-collections-control-flow/project/README.md)

### 04 Functions and Functional Programming

- [020 Defining and Calling Functions](sections/04-functions/guide-020.md) | [Assignment](sections/04-functions/assignments/020/README.md)
- [021 Advanced Function Arguments](sections/04-functions/guide-021.md) | [Assignment](sections/04-functions/assignments/021/README.md)
- [022 Scope, Namespaces and Closures](sections/04-functions/guide-022.md) | [Assignment](sections/04-functions/assignments/022/README.md)
- [023 Lambda and Higher-Order Functions](sections/04-functions/guide-023.md) | [Assignment](sections/04-functions/assignments/023/README.md)
- [024 Recursion and Functional Utilities](sections/04-functions/guide-024.md) | [Assignment](sections/04-functions/assignments/024/README.md)
- [025 Writing Clean and Reusable Functions](sections/04-functions/guide-025.md) | [Assignment](sections/04-functions/assignments/025/README.md)
- [Section project](sections/04-functions/project/README.md)

### 05 Modules, Packages and Dependency Management

- [026 Modules and the Python Import System](sections/05-modules-packages/guide-026.md) | [Assignment](sections/05-modules-packages/assignments/026/README.md)
- [027 Packages and Application Structure](sections/05-modules-packages/guide-027.md) | [Assignment](sections/05-modules-packages/assignments/027/README.md)
- [028 Python Application Entry Points](sections/05-modules-packages/guide-028.md) | [Assignment](sections/05-modules-packages/assignments/028/README.md)
- [029 Dependencies and Reproducible Environments](sections/05-modules-packages/guide-029.md) | [Assignment](sections/05-modules-packages/assignments/029/README.md)
- [030 Professional Project Architecture](sections/05-modules-packages/guide-030.md) | [Assignment](sections/05-modules-packages/assignments/030/README.md)
- [Project](sections/05-modules-packages/project/README.md)

### 06 Object-Oriented Python

- [031 Classes, Objects and Initialization](sections/06-object-oriented-python/guide-031.md) | [Assignment](sections/06-object-oriented-python/assignments/031/README.md)
- [032 Class Attributes and Method Types](sections/06-object-oriented-python/guide-032.md) | [Assignment](sections/06-object-oriented-python/assignments/032/README.md)
- [033 Encapsulation and Properties](sections/06-object-oriented-python/guide-033.md) | [Assignment](sections/06-object-oriented-python/assignments/033/README.md)
- [034 Inheritance, Polymorphism and MRO](sections/06-object-oriented-python/guide-034.md) | [Assignment](sections/06-object-oriented-python/assignments/034/README.md)
- [035 Composition and Abstract Interfaces](sections/06-object-oriented-python/guide-035.md) | [Assignment](sections/06-object-oriented-python/assignments/035/README.md)
- [036 Dataclasses and Modern Data Models](sections/06-object-oriented-python/guide-036.md) | [Assignment](sections/06-object-oriented-python/assignments/036/README.md)
- [037 Professional Object-Oriented Design](sections/06-object-oriented-python/guide-037.md) | [Assignment](sections/06-object-oriented-python/assignments/037/README.md)
- [Project](sections/06-object-oriented-python/project/README.md)

### 07 Advanced Python Language Features

- [038 Iterables, Iterators and the Iterator Protocol](sections/07-advanced-python/guide-038.md) | [Assignment](sections/07-advanced-python/assignments/038/README.md)
- [039 Generators and Lazy Evaluation](sections/07-advanced-python/guide-039.md) | [Assignment](sections/07-advanced-python/assignments/039/README.md)
- [040 Decorators and Function Wrappers](sections/07-advanced-python/guide-040.md) | [Assignment](sections/07-advanced-python/assignments/040/README.md)
- [041 Context Managers and Resource Management](sections/07-advanced-python/guide-041.md) | [Assignment](sections/07-advanced-python/assignments/041/README.md)
- [042 Python Data Model and Special Methods](sections/07-advanced-python/guide-042.md) | [Assignment](sections/07-advanced-python/assignments/042/README.md)
- [043 Descriptors and Attribute Management](sections/07-advanced-python/guide-043.md) | [Assignment](sections/07-advanced-python/assignments/043/README.md)
- [044 Advanced Class Features and Metaprogramming](sections/07-advanced-python/guide-044.md) | [Assignment](sections/07-advanced-python/assignments/044/README.md)
- [Project](sections/07-advanced-python/project/README.md)

### 08 Type Safety, Exception Handling and Debugging

- [045 Modern Python Type Annotations](sections/08-typing-errors-debugging/guide-045.md) | [Assignment](sections/08-typing-errors-debugging/assignments/045/README.md)
- [046 Advanced Typing and Protocols](sections/08-typing-errors-debugging/guide-046.md) | [Assignment](sections/08-typing-errors-debugging/assignments/046/README.md)
- [047 Runtime Data Validation with Pydantic](sections/08-typing-errors-debugging/guide-047.md) | [Assignment](sections/08-typing-errors-debugging/assignments/047/README.md)
- [048 Professional Exception Handling](sections/08-typing-errors-debugging/guide-048.md) | [Assignment](sections/08-typing-errors-debugging/assignments/048/README.md)
- [049 Debugging Python with VS Code and pdb](sections/08-typing-errors-debugging/guide-049.md) | [Assignment](sections/08-typing-errors-debugging/assignments/049/README.md)
- [050 Investigating and Fixing Application Failures](sections/08-typing-errors-debugging/guide-050.md) | [Assignment](sections/08-typing-errors-debugging/assignments/050/README.md)
- [Project](sections/08-typing-errors-debugging/project/README.md)

### 09 Standard Library and External Integrations

- [051 Files, Directories and Operating System Interaction](sections/09-standard-library/guide-051.md) | [Assignment](sections/09-standard-library/assignments/051/README.md)
- [052 Data Formats and Application Configuration](sections/09-standard-library/guide-052.md) | [Assignment](sections/09-standard-library/assignments/052/README.md)
- [053 Essential Standard Library Utilities](sections/09-standard-library/guide-053.md) | [Assignment](sections/09-standard-library/assignments/053/README.md)
- [054 System Commands and HTTP Integration](sections/09-standard-library/guide-054.md) | [Assignment](sections/09-standard-library/assignments/054/README.md)
- [055 Database Programming with SQLite](sections/09-standard-library/guide-055.md) | [Assignment](sections/09-standard-library/assignments/055/README.md)
- [Project](sections/09-standard-library/project/README.md)

### 10 Professional Python Engineering and Capstone

- [056 Automated Testing with pytest](sections/10-professional-python/guide-056.md) | [Assignment](sections/10-professional-python/assignments/056/README.md)
- [057 Code Quality and Static Analysis](sections/10-professional-python/guide-057.md) | [Assignment](sections/10-professional-python/assignments/057/README.md)
- [058 Logging and Production Coding Practices](sections/10-professional-python/guide-058.md) | [Assignment](sections/10-professional-python/assignments/058/README.md)
- [059 Capstone Application Implementation](sections/10-professional-python/guide-059.md) | [Assignment](sections/10-professional-python/assignments/059/README.md)
- [060 Packaging, Execution and Continuous Integration](sections/10-professional-python/guide-060.md) | [Assignment](sections/10-professional-python/assignments/060/README.md)
- [Project](capstone/README.md)
