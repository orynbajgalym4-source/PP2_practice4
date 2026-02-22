This README provides a concise overview of the key Python programming concepts and modules covered in the sources, including iterators, generators, and standard library modules for date/time, JSON, and mathematics.

---

# Python Core Concepts and Modules README

## 1. Iterators and Iterables
**Iterators** are objects that contain a countable number of values and implement the **iterator protocol**, which consists of the `__iter__()` and `__next__()` methods. 
*   **Iterables:** Containers like lists, tuples, dictionaries, and sets are iterables from which an iterator can be obtained using the `iter()` method.
*   **The Protocol:** The `__iter__()` method must return the iterator object itself, while `__next__()` returns the next item in the sequence. 
*   **StopIteration:** To prevent infinite loops, the `StopIteration` statement is raised when the sequence is exhausted.

## 2. Generators
**Generators** are special functions that return an iterator object but are simpler to write than class-based iterators.
*   **The `yield` Keyword:** Unlike `return`, which terminates a function, `yield` pauses execution, returns a value, and **saves the function's state** to resume later.
*   **Efficiency:** Generators use **lazy evaluation**, producing values **on-the-fly** only when requested. This makes them highly memory-efficient for handling large datasets or infinite sequences like the Fibonacci series.
*   **Advanced Control:** Generators support methods like `send()` to inject values into the function and `close()` to terminate execution.

## 3. Date and Time (`datetime` module)
The `datetime` module supplies classes for manipulating dates and times efficiently.
*   **Aware vs. Naive:** **Aware** objects include timezone information to locate themselves relative to other moments, whereas **naive** objects do not contain enough information to be unambiguous.
*   **Core Types:** 
    *   `date`: Idealized calendar date (year, month, day).
    *   `time`: Idealized time independent of any day.
    *   `datetime`: A combination of a date and a time.
    *   `timedelta`: Represents the **duration** or difference between two points in time.
*   **Formatting:** Use `strftime()` to convert objects into readable strings and `strptime()` to parse strings into date/time objects.

## 4. JSON Handling (`json` module)
JSON is a lightweight data interchange format. The `json` module allows Python to work with JSON data through encoding and decoding.
*   **Serialization (Python to JSON):** `json.dumps()` converts a Python object into a JSON string. Parameters like `indent` and `sort_keys` can be used to format and order the output.
*   **Deserialization (JSON to Python):** `json.loads()` parses a JSON string into a Python dictionary.
*   **Compatibility:** Python types like `dict`, `list`, and `tuple` map directly to JSON objects and arrays.

## 5. Mathematical Functions (`math` module)
Python provides built-in functions and a dedicated `math` module for complex operations.
*   **Built-in:** `min()` and `max()` find extreme values in an iterable, while `abs()` returns absolute values.
*   **Math Module:** Includes `math.sqrt()` for square roots, `math.ceil()` and `math.floor()` for rounding, and constants like `math.pi`.
