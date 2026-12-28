# 🐍 Python: Basics & Strings

> 📝 My personal notes and practice from Osama Elzero Web School Python course (Videos 3–18).

---

## 📌 Basics
- **Comments**: `# This is a comment`
- **Variables**: `name = "Abderrahmane"`, `age = 20`
- **Data Types**: `str`, `int`, `float`, `bool`, `list`, `tuple`, `set`, `dict`

---

## 🔤 Strings Basics
- A string is text enclosed in single `' '`, double `" "`, or triple `''' '''` quotes.
- **Escaping characters**: `\n` (new line), `\t` (tab), `\"` / `\'`.

> 💡 *Example*:
```python
name = "Abderrahmane"
print("Hello\nWorld")   # new line
print("Hello\tWorld")   # tab
```

---

## ➕ Concatenation
- Joining strings using `+` or repeating using `*`.

> 💡 *Example*:
```python
first = "Abderrahmane"
last = "Benrouissi"
full = first + " " + last
print(full * 2)
```

---

## 🔍 Indexing & Slicing
- **Indexing**: Access a single character by its position (`0` is first, `-1` is last).
- **Slicing**: `[start:end:step]` (end is not included).

> 💡 *Example*:
```python
text = "Python"
print(text[0])      # P
print(text[-1])     # n
print(text[1:4])    # yth
print(text[::2])    # Pto
print(text[::-1])   # nohtyP (reversed)
```

---

## 🛠️ Common String Methods
- `upper()` / `lower()` → change case
- `strip()` / `lstrip()` / `rstrip()` → remove spaces
- `capitalize()` / `title()` / `swapcase()`
- `count()` / `index()` / `find()`
- `split()` / `join()`
- `replace()` / `center()` / `zfill()`

> 💡 *Example*:
```python
s = "  hello world  "
print(s.strip())          # "hello world"
print(s.upper())          # "  HELLO WORLD  "
print("hello".capitalize()) # "Hello"
print("hello".center(11, "*")) # "***hello***"
print("5".zfill(3))       # "005"
print("a-b-c".split("-")) # ['a', 'b', 'c']
print("-".join(["a", "b", "c"])) # "a-b-c"
print("hello".replace("l", "x")) # "hexxo"
```

---

## 🧵 String Formatting
- Old style: `%s`, `%d`
- `.format()`
- **f-strings** (modern and easiest): `f"Hello {name}"`

> 💡 *Example*:
```python
name = "Abderrahmane"
age = 20
print("My name is %s and I am %d" % (name, age))
print("My name is {} and I am {}".format(name, age))
print(f"My name is {name} and I am {age}")
```
---

> ✅ Note: My personal summarized notes for learning purposes.
