# 🎯 OverTheWire: Bandit Labs (Levels 0 → 13)

> 📝 My personal walkthrough notes for Bandit (completed levels 0–12).
> ⚠️ Passwords and private keys are NOT included here for security/ethical reasons.

---

## 📌 What is Bandit?
Bandit is a beginner-friendly Linux wargame from OverTheWire designed to practice command-line skills, file permissions, searching, and text/data processing.

---

## 🧠 Skills & Commands Learned (with Examples)

### Levels 0 → 4: Navigation & Special Filenames
- Connecting via SSH:
  ```bash
  ssh bandit0@bandit.labs.overthewire.org -p 2220
  ```
- Reading files with tricky names:
  - Dashed filename (`-`):
    ```bash
    cat ./- 
    ```
  - Filename with spaces:
    ```bash
    cat "spaces in this filename"
    ```
  - Hidden file:
    ```bash
    ls -la
    cat .hidden
    ```

### Levels 4 → 7: Finding Files by Attributes
- Identify file type:
  ```bash
  file ./*
  ```
- Find human-readable file of specific size:
  ```bash
  find inhere -type f -size 1033c ! -executable
  ```
- Search entire filesystem by user, group, and size (suppressing permission errors):
  ```bash
  find / -user bandit7 -group bandit6 -size 33c 2>/dev/null
  ```

### Levels 7 → 10: Text Processing & Filtering
- Find a word next to a keyword:
  ```bash
  grep "millionth" data.txt
  ```
- Find the only line that appears once:
  ```bash
  sort data.txt | uniq -u
  ```
- Extract human-readable strings containing `=`:
  ```bash
  strings data.txt | grep "="
  ```

### Level 10 → 11: Base64 Decoding
- Decode a Base64-encoded file:
  ```bash
  base64 -d data.txt
  ```

### Level 11 → 12: ROT13 (Caesar Cipher)
- Letters were rotated by 13 positions.
- Solved using **CyberChef** (Magic / ROT13 operation).
- Command-line alternative using `tr`:
  ```bash
  cat data.txt | tr 'A-Za-z' 'N-ZA-Mn-za-m'
  ```

### Level 12 → 13: Hexdump + Repeated Compression Chain
- Create a safe temporary working directory:
  ```bash
  mktemp -d
  cd /tmp/tmp.XXXXXXXXXX
  ```
- Copy the original file:
  ```bash
  cp ~/data.txt .
  ```
- Reverse the hexdump into binary:
  ```bash
  xxd -r data.txt > data.bin
  ```
- Inspect file type, rename with proper extension, and decompress step by step:
  ```bash
  file data.bin
  mv data.bin data.gz
  gunzip data.gz

  file data
  tar -xf data
  file data5.bin
  tar -xf data5.bin

  mv data6.bin data6.bz2
  bunzip2 data6.bz2

  mv data8.bin data8.gz
  gunzip data8.gz
  cat data8
  ```
- Archives/types handled in the chain: **gzip, tar, bzip2, gzip**.

---

## 🛠️ Key Takeaway
Hands-on practice with real Linux commands builds confidence in:
- File system navigation & hidden/special filenames
- Finding files by size, permissions, owner, and group
- Text filtering (`grep`, `sort`, `uniq`, `strings`, `tr`)
- Encoding/decoding (`base64`, ROT13)
- Binary inspection (`file`, `xxd`) and archive extraction (`tar`, `gunzip`, `bunzip2`)

---

> ✅ Notes are my own summaries for educational purposes only.
