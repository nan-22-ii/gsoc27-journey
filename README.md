# GSoC 2027 Journey 🚀

Welcome to my GSoC 2027 preparation journey!

I am a second-year Electronics and Computer Science engineering student working towards becoming an open-source contributor and applying for **Google Summer of Code 2027**.

This repository documents my learning progress, coding practice, projects, and open-source contribution journey.

## 🎯 My Goals

- Strengthen my Python programming skills.
- Build a strong foundation in Data Structures and Algorithms.
- Learn Git and GitHub workflows.
- Explore Artificial Intelligence and Machine Learning.
- Understand open-source development and collaboration.
- Explore GSoC organizations and their projects.
- Make meaningful contributions to open-source projects.

## 📚 What I Am Learning

### Python Programming

- Python fundamentals
- Variables, data types and operators
- Conditional statements and loops
- Functions, parameters and return values
- Input validation and exception handling
- Lists, tuples, dictionaries and sets
- File handling and string manipulation
- Writing reusable and well-documented code
- Beginner Python projects

### Git and GitHub

- Git fundamentals and version control
- Repository creation and cloning
- Staging, committing and pushing changes
- Branching and merging
- `.gitignore`
- GitHub Skills: Introduction to GitHub
- Pull requests and code reviews

### Upcoming Learning Areas

- Data Structures and Algorithms
- Artificial Intelligence and Machine Learning
- Open-source contribution workflows
- Working with real-world codebases

## 💻 Python Practice Projects

Here are some of the programs I have built while strengthening my Python fundamentals:

| Project                | Concepts Practised                                                            |
| ---------------------- | ----------------------------------------------------------------------------- |
| BMI Calculator         | Input handling, calculations                                                  |
| Grade Calculator       | Conditional statements, validation                                            |
| Leap Year Checker      | Functions, Boolean logic                                                      |
| Multiplication Table   | Loops, functions                                                              |
| Prime Checker          | Loops, mathematical logic                                                     |
| Star Pattern Printer   | Nested loops, functions                                                       |
| Tip Splitter           | Arithmetic, input handling                                                    |
| To-Do Manager          | Python fundamentals, data handling                                            |
| Word Frequency Counter | File handling, dictionaries, string manipulation, exception handling, sorting |

### 📌 Featured Project: Word Frequency Counter

A Python program that reads text from a file and calculates how frequently each word appears.

**Features:**

- Reads text from a `.txt` file.
- Converts text to lowercase.
- Removes punctuation.
- Counts word occurrences using dictionaries.
- Sorts words by frequency in descending order.
- Handles missing files and empty files.

**Concepts used:**

- File handling
- Dictionaries and the `get()` method
- String methods
- Exception handling
- `sorted()` and `lambda`
- Basic data processing

## 📂 Repository Structure

```text
gsoc27-journey/
│
├── word_frequency_counter/
│   ├── sample.txt
│   └── word_counter.py
│
├── .gitignore
├── README.md
├── hello.py
├── BMI_calculator.py
├── grade_calculator.py
├── leap_yrs_checker.py
├── Multiplication_table.py
├── prime_checker.py
├── star_pattern_printer.py
├── tip_splitter.py
└── toDo_manager.py
```

## 🌱 My Learning Progress

### Python

- [x] Learn Python fundamentals
- [x] Practise conditional statements and loops
- [x] Practise input validation and exception handling
- [x] Learn functions and parameters
- [x] Understand return statements and variable scope
- [x] Practise docstrings
- [x] Learn lists and tuples
- [x] Learn dictionaries and sets
- [x] Practise file handling
- [x] Build beginner Python projects
- [ ] Strengthen problem-solving skills
- [ ] Learn intermediate Python concepts

### Git and GitHub

- [x] Install and configure Git
- [x] Create a GitHub repository
- [x] Clone a repository
- [x] Make commits and push changes
- [x] Practise Git branching and merging
- [x] Complete GitHub Skills: Introduction to GitHub
- [x] Add a Python `.gitignore`
- [ ] Complete my first Pull Request workflow
- [ ] Practise collaborating on repositories
- [ ] Learn code reviews

### Open Source and GSoC

- [ ] Understand open-source contribution workflows
- [ ] Explore GSoC 2027 organizations
- [ ] Identify suitable projects
- [ ] Make my first open-source contribution
- [ ] Interact with project communities
- [ ] Work towards a strong GSoC application

## 📈 My Approach

I believe in learning by doing.

I am documenting my progress, practising consistently, building small projects, and gradually working towards contributing to real-world open-source projects.

---

**Starting small, learning consistently, and building towards GSoC 2027! 🚀**
## Day 16 - Big-O and Recursion

### Fibonacci Performance Comparison

Input: n = 30

| Algorithm | Execution Time |
|---|---:|
| Naive Recursive Fibonacci | 0.163143 seconds |
| Memoized Fibonacci | 0.0000525 seconds |

Memoization significantly improves performance by storing
previously calculated Fibonacci values.

### Concepts Learned
- Time and space complexity
- Big-O notation
- Recursion and base cases
- Recursive factorial and Fibonacci
- Memoization using functools.cache
- Performance measurement using timeit