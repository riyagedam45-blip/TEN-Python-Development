# Day 3 Task 1: Asynchronous IO with asyncio

## Project Overview

This project demonstrates asynchronous programming in Python using asyncio and aiohttp. It downloads multiple API resources concurrently and saves the responses as JSON files.

## Features

- Asynchronous HTTP requests using aiohttp.
- Concurrent downloads using asyncio.gather().
- URL validation and error handling.
- HTTP response status checking.
- JSON response processing.
- Automatic output directory creation.
- Audit report generation.
- Unit testing using unittest.

## Technologies Used

- Python 3.12
- asyncio
- aiohttp
- JSON
- unittest

## Installation

```bash
python -m pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
```

## Run Tests

```bash
python -m unittest test_main -v
```

## Output

The output folder contains:

- resource_1.json
- resource_2.json
- resource_3.json
- audit_summary.txt

## Learning Outcome

Learned asynchronous programming, concurrent API requests, exception handling, JSON processing, and unit testing in Python.
