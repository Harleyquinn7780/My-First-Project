# My-First-Project
SIS2026

[![CI](https://github.com/Harleyquinn7780/My-First-Project/actions/workflows/ci.yml/badge.svg)](https://github.com/Harleyquinn7780/My-First-Project/actions/workflows/ci.yml)
![Coverage](./coverage.svg)
[![codecov](https://codecov.io/gh/Harleyquinn7780/My-First-Project/branch/main/graph/badge.svg)](https://codecov.io/gh/Harleyquinn7780/My-First-Project)

Welcome to my first GitHub repository! 🎉

## About
This is a practice repository where I'm learning how to use GitHub.

## What I'm Learning
- Creating repositories
- Making commits
- Working with branches
- Opening pull requests

## How to Use
Clone this repository and explore the files.

```bash
git clone https://github.com/HarleyQuynn7780/my-first-project.git
```

## Sample Package & Tests
This repo includes a small `calculator` package (`src/calculator/`) used to practice
unit testing and coverage:

- `operations` — arithmetic (`add`, `subtract`, `multiply`, `divide`, `power`)
- `stats` — `mean`, `median`, `variance`, `std_dev`
- `string_utils` — `reverse`, `is_palindrome`, `word_count`, `capitalize_words`
- `geometry` — `circle_area`, `rectangle_area`, `triangle_area`, `hypotenuse`
- `sequences` — `factorial`, `fibonacci`, `is_prime`, `gcd`
- `temperature` — `celsius_to_fahrenheit`, `fahrenheit_to_celsius`, `celsius_to_kelvin`, `kelvin_to_celsius`
- `collections_utils` — `unique`, `chunk`, `flatten`, `frequencies`

### Running the tests
```bash
pip install -r requirements-dev.txt
python -m pytest
```
Coverage is reported automatically (`--cov=calculator`). To refresh the coverage badge:
```bash
genbadge coverage -i coverage.xml -o coverage.svg
```

## Author
Lisa Drown — [@yHarleyQuynn](https://github.com/HarleyQuynn7780)
