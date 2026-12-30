# 🐍 Python: Loops (While & For)

> 📝 My summarized notes from Osama Elzero Web School Python course (Videos 45–50).

---

## 🔁 While Loop
- Repeats a block **as long as** the condition is True.
- Be careful of infinite loops (update the condition variable!).

> 💡 *Example*:
```python
i = 1
while i <= 5:
    print(i)
    i += 1
```

### While ... Else
- `else` runs when the loop ends **without** `break`.

```python
i = 1
while i <= 3:
    print(i)
    i += 1
else:
    print("Loop finished")
```

---

## 🔄 For Loop
- Iterates over a sequence (string, list, tuple, set, dict, `range`).

> 💡 *Example*:
```python
for letter in "Python":
    print(letter)

for num in range(1, 6):
    print(num)
```

### `range()` Options
- `range(stop)` → 0 to stop-1
- `range(start, stop)` → start to stop-1
- `range(start, stop, step)` → with step

> 💡 *Example*:
```python
for n in range(2, 11, 2):
    print(n)  # 2 4 6 8 10
```

---

## 🪆 Nested Loops
- A loop inside another loop.

> 💡 *Example*:
```python
for i in range(1, 4):
    for j in range(1, 3):
        print(f"i={i}, j={j}")
```

---

## 🛑 Break, Continue, Pass
- `break` → stops the loop completely
- `continue` → skips current iteration and goes to next
- `pass` → does nothing (placeholder)

> 💡 *Example*:
```python
for i in range(1, 6):
    if i == 3:
        break
    print(i)  # 1 2

for i in range(1, 6):
    if i == 3:
        continue
    print(i)  # 1 2 4 5
```

---

> ✅ Note: My personal summarized notes for learning purposes.
