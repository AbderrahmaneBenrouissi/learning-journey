# 🐍 Python: Lists, Tuples, Sets & Dictionaries

> 📝 My personal summarized notes and practice from Osama Elzero Web School Python course (Videos 19–29 + Dictionary).

---

## 📋 Lists

- **List**: Ordered, mutable (can be changed), allows duplicates.
- Created with square brackets: `[1, 2, 3]`.

### Indexing & Slicing
```python
my_list = ["a", "b", "c", "d"]
print(my_list[0])      # a
print(my_list[-1])     # d
print(my_list[1:3])    # ['b', 'c']
```

### Common List Methods 🛠️
- `append(x)` → add one item to the end
- `extend(iterable)` → add multiple items
- `insert(index, x)` → insert at a specific position
- `remove(x)` → remove first matching item
- `pop(index)` → remove and return item (default: last)
- `clear()` → remove all items
- `index(x)` → find position of item
- `count(x)` → count occurrences
- `sort()` / `reverse()` → sort / reverse in place
- `copy()` → shallow copy

> 💡 *Example*:
```python
nums = [3, 1, 2]
nums.append(4)       # [3, 1, 2, 4]
nums.sort()          # [1, 2, 3, 4]
nums.reverse()       # [4, 3, 2, 1]
nums.remove(3)       # [4, 2, 1]
```

---

## 📦 Tuples

- **Tuple**: Ordered, **immutable** (cannot be changed), allows duplicates.
- Created with parentheses: `(1, 2, 3)` or without: `1, 2, 3`.
- Faster and safer for fixed data.

### Indexing & Slicing
```python
my_tuple = ("a", "b", "c")
print(my_tuple[0])     # a
print(my_tuple[-1])    # c
```

### Tuple Unpacking 📤
```python
x, y, z = (10, 20, 30)
print(x, y, z)         # 10 20 30
```

### Common Tuple Methods
- `count(x)` → count occurrences
- `index(x)` → find position

> 💡 *Example*:
```python
t = (1, 2, 2, 3)
print(t.count(2))      # 2
print(t.index(3))      # 3
```

---

## 🎯 Sets

- **Set**: Unordered, mutable, **no duplicates**.
- Created with curly braces: `{1, 2, 3}` or `set()`.
- Great for removing duplicates and set operations.

### Common Set Methods 🛠️
- `add(x)` → add item
- `remove(x)` / `discard(x)` → remove item (`remove` raises error if missing, `discard` does not)
- `pop()` → remove random item
- `clear()` → remove all
- `copy()` → copy set
- `update(iterable)` → add multiple items

### Set Operations ➕➖
- `union()` or `|` → all unique items
- `intersection()` or `&` → common items
- `difference()` or `-` → items in first but not second
- `symmetric_difference()` or `^` → items in either but not both
- `issubset()` / `issuperset()` / `isdisjoint()`

> 💡 *Example*:
```python
a = {1, 2, 3}
b = {2, 3, 4}

print(a | b)   # {1, 2, 3, 4} union
print(a & b)   # {2, 3} intersection
print(a - b)   # {1} difference
print(a ^ b)   # {1, 4} symmetric difference
```

---

## 📖 Dictionaries

- **Dictionary**: A collection of **key: value** pairs.
- **Mutable** (can be changed), preserves insertion order, and **no duplicate keys** (a new value overwrites the old one).
- Created with curly braces `{ }` or `dict()`.

> 💡 *Example*:
```python
user = {
    "name": "Abderrahmane",
    "age": 17,
    "country": "Algeria"
}
```

### Accessing Values 🔑
- `dict[key]` → raises `KeyError` if key does not exist.
- `dict.get(key, default)` → safer, returns `None` or default if key is missing.

> 💡 *Example*:
```python
print(user["name"])            # Abderrahmane
print(user.get("age"))         # 17
print(user.get("city", "N/A")) # N/A (no error)
```

### Adding & Updating ✏️
- `dict[key] = value` → adds a new key or updates an existing one.
- `dict.update({...})` → updates multiple keys at once.

> 💡 *Example*:
```python
user["age"] = 18
user.update({"role": "Student"})
```

### Common Dictionary Methods 🛠️
- `keys()` → returns all keys
- `values()` → returns all values
- `items()` → returns key-value pairs
- `pop(key)` → removes key and returns its value
- `popitem()` → removes the last inserted pair
- `clear()` → removes all items
- `copy()` → shallow copy
- `setdefault(key, default)` → returns value if exists, else inserts default
- `fromkeys(iterable, value)` → creates a dict from keys

> 💡 *Example*:
```python
print(user.keys())
print(user.values())
print(user.items())
print(user.pop("role"))
```

### Looping Through a Dictionary 🔄
```python
# Keys (default)
for key in user:
    print(key)

# Keys and values
for key, value in user.items():
    print(f"{key}: {value}")

# Values only
for value in user.values():
    print(value)
```

### Nested Dictionaries 🧩
```python
students = {
    "ahmed": {"age": 18, "course": "Python"},
    "sara": {"age": 19, "course": "Linux"}
}
print(students["ahmed"]["course"])  # Python
```

---

## 📊 Quick Comparison

| Type | Ordered? | Mutable? | Duplicates? | Syntax |
|---|---|---|---|---|
| List 📋 | ✅ Yes | ✅ Yes | ✅ Yes | `[ ]` |
| Tuple 📦 | ✅ Yes | ❌ No | ✅ Yes | `( )` |
| Set 🎯 | ❌ No | ✅ Yes | ❌ No | `{ }` |
| Dictionary 📖 | ✅ Yes (insertion order) | ✅ Yes | ❌ No (keys) | `{k: v}` |

---

## ✍️ My Own Practice

> ✅ Note: My personal summarized notes for learning purposes.
