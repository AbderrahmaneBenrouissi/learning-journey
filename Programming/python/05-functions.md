# 🐍 Python: Functions

> 📝 My summarized notes from Osama Elzero Web School Python course (Videos 51–58).

---

## 🧩 Defining a Function
- Use `def` to create a function.
- Code inside runs only when the function is called.

> 💡 *Example*:
```python
def greet():
    print("Hello!")

greet()
```

---

## 📥 Parameters & Arguments
- Parameters are defined in the function; arguments are passed when calling.

> 💡 *Example*:
```python
def greet(name):
    print(f"Hello, {name}")

greet("Abderrahmane")
```

### Default Parameters
```python
def greet(name, lang="Python"):
    print(f"Hello {name}, welcome to {lang}")

greet("Ali")            # uses default
greet("Ali", "Linux")   # overrides default
```

### Keyword Arguments
```python
def info(name, age):
    print(name, age)

info(age=17, name="Abderrahmane")
```

---

## 📦 Packing & Unpacking (`*args` and `**kwargs`)
- `*args` → collects extra positional arguments as a **tuple**.
- `**kwargs` → collects extra keyword arguments as a **dict**.

> 💡 *Example*:
```python
def sum_all(*nums):
    return sum(nums)

print(sum_all(1, 2, 3, 4))  # 10

def show_info(**data):
    for k, v in data.items():
        print(f"{k}: {v}")

show_info(name="Ali", age=17)
```

---

## 🔙 Return Statement
- `return` sends a value back and ends the function.

> 💡 *Example*:
```python
def add(a, b):
    return a + b

result = add(3, 5)
print(result)  # 8
```

---

## 🌍 Variable Scope
- **Local**: defined inside a function, exists only there.
- **Global**: defined outside, accessible everywhere (modifying needs `global`).

> 💡 *Example*:
```python
x = 10  # global

def test():
    x = 5  # local (different variable)
    print(x)

test()   # 5
print(x) # 10
```

---

> ✅ Note: My personal summarized notes for learning purposes.
