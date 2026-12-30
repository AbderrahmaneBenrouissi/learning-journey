# 🐍 Python: Files & Modules

> 📝 My summarized notes from Osama Elzero Web School Python course (Videos 59–64).

---

## 📂 Opening Files
- `open(filename, mode)` returns a file object.
- Modes:
  - `"r"` read (default, error if missing)
  - `"w"` write (creates/overwrites)
  - `"a"` append (adds to end)
  - `"x"` create (error if exists)
  - `"b"` binary mode (e.g., `"rb"`, `"wb"`)

> 💡 *Example*:
```python
f = open("notes.txt", "r")
content = f.read()
print(content)
f.close()
```

---

## 📖 Reading Files
- `read()` → all content as one string
- `readline()` → one line at a time
- `readlines()` → list of lines

> 💡 *Example*:
```python
with open("notes.txt", "r") as f:
    for line in f:
        print(line.strip())
```

---

## ✍️ Writing & Appending
> 💡 *Example*:
```python
with open("notes.txt", "w") as f:
    f.write("Day 1: Linux basics\n")

with open("notes.txt", "a") as f:
    f.write("Day 2: Python files\n")
```

---

## ✅ Using `with open(...)`
- Automatically closes the file even if an error happens.
- Safer and cleaner than manual `close()`.

---

## 📦 Modules
- A module is a Python file containing functions/variables you can reuse.
- Built-in modules: `os`, `sys`, `math`, `random`, `datetime`.

> 💡 *Example*:
```python
import math
print(math.sqrt(16))   # 4.0

from random import randint
print(randint(1, 10))
```

### Import with Alias
```python
import math as m
print(m.pi)
```

### `dir()` and Help
```python
import math
print(dir(math))
```

---

## 🧰 Useful Built-in Functions (Brief)
- `len()`, `sum()`, `min()`, `max()`, `abs()`, `round()`
- `enumerate()`, `zip()`, `map()`, `filter()`

> 💡 *Example*:
```python
names = ["Ali", "Sara"]
for i, name in enumerate(names, 1):
    print(i, name)
```

---

> ✅ Note: My personal summarized notes for learning purposes.
