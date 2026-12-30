# 🐍 Python: Operators & Conditional Statements

> 📝 My summarized notes from Osama Elzero Web School Python course (Videos 33–44).

---

## ➗ Arithmetic Operators
- `+` addition, `-` subtraction, `*` multiplication
- `/` true division (float), `//` floor division (int), `%` modulo, `**` power

> 💡 *Example*:
```python
print(10 / 3)   # 3.3333
print(10 // 3)  # 3
print(10 % 3)   # 1
print(2 ** 3)   # 8
```

---

## ⚖️ Comparison Operators
- `==` equal, `!=` not equal
- `>` greater, `<` less, `>=` greater or equal, `<=` less or equal
- Returns `True` or `False`

> 💡 *Example*:
```python
print(5 == 5)   # True
print(5 != 3)   # True
print(5 > 10)   # False
```

---

## 🔗 Logical Operators
- `and` → True if both are True
- `or` → True if at least one is True
- `not` → reverses the boolean value

> 💡 *Example*:
```python
age = 17
print(age >= 13 and age <= 19)  # True
print(age < 10 or age > 15)     # True
print(not True)                 # False
```

---

## 🔢 Bitwise Operators
- `&` AND, `|` OR, `^` XOR, `~` NOT
- `<<` left shift, `>>` right shift

> 💡 *Example*:
```python
print(5 & 3)    # 1
print(5 | 3)    # 7
print(5 ^ 3)    # 6
print(5 << 1)   # 10
```

---

## 📝 Assignment Operators
- `=`, `+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `**=`

> 💡 *Example*:
```python
x = 10
x += 5   # x = 15
x *= 2   # x = 30
```

---

## 🔍 Membership & Identity Operators
- **Membership**: `in`, `not in` (checks inside a sequence)
- **Identity**: `is`, `is not` (checks if two variables point to the same object)

> 💡 *Example*:
```python
text = "Python"
print("Py" in text)      # True
print("Java" not in text) # True
```

---

## 🔀 Conditional Statements (If / Elif / Else)
- `if` → runs block if condition is True
- `elif` → checks another condition
- `else` → runs if none of the above is True

> 💡 *Example*:
```python
score = 85
if score >= 90:
    print("A")
elif score >= 75:
    print("B")
else:
    print("C")
```

### Nested If & Ternary Conditional 🧩
```python
# Nested
if age >= 18:
    if has_id:
        print("Access granted")

# Ternary
result = "Adult" if age >= 18 else "Minor"
```
---

> ✅ Note: My personal summarized notes for learning purposes.
