# 🔐 Cryptography Fundamentals

> 📝 My personal summarized notes from CyberForge learning path, with simple examples to understand each concept.

---

## 🔎 Introduction to Cryptography

- **Cryptography**: The practice of securing information so only intended recipients can read it.
- **Plaintext** 📄: Original readable message.
- **Ciphertext** 🔒: Encrypted, unreadable message.
- **Cipher** ⚙️: The algorithm used to encrypt/decrypt.
- **Key** 🗝️: Secret value used by the cipher.

> 💡 *Example*:
> Sending `"Hello"` (plaintext) turns into `"Xq9#kL"` (ciphertext) using an encryption algorithm and a key.

---

## 🔄 Encoding vs Encryption vs Hashing

- **Encoding** 🏷️: Changing data format for compatibility/transport — **NOT for security** (reversible by anyone).
- **Encryption** 🔐: Protecting data using a key — **reversible only with the right key**.
- **Hashing** 🧬: Creating a fixed-size fingerprint of data — **one-way (cannot be reversed)**.

> 💡 *Example*:
> - Encoding: `"A"` → Base64 `"QQ=="`
> - Encryption: `"Hello"` → AES ciphertext (needs key to decrypt)
> - Hashing: `"password123"` → SHA-256 hash (cannot go back to original)

---

## 🏷️ Encoding & Hashing

### Encoding
- Used for data representation: **ASCII**, **Base64**, **Hex**.
- *Example*: Base64 of `"Cyber"` is `"Q3liZXI="`.

### Hashing
- **One-way function**: produces a fixed-length digest.
- Used for: **integrity checks**, **password storage**.
- Common algorithms: **MD5** (weak/outdated), **SHA-1** (weak), **SHA-256** (strong).
- **Salt** 🧂: Random data added before hashing passwords to prevent rainbow table attacks.

> 💡 *Example*:
```text
SHA-256("hello") = 2cf24dba5fb0a30e26e83b2ac5b9e29e...
```

---

## 🔐 Encryption

### Symmetric Encryption 🔁
- Same key for encryption and decryption.
- Fast; good for large data.
- *Example*: **AES**, **DES** (outdated).

### Asymmetric Encryption 🔑🔓
- Two keys: **Public Key** (encrypt) and **Private Key** (decrypt).
- Slower; used for key exchange and digital signatures.
- *Example*: **RSA**, **ECC**.

> 💡 *Example*:
> Anyone can encrypt a message with your **public key**, but only you can decrypt it with your **private key**.

---

## ✍️ Encryption & Digital Signatures

- **Digital Signature**: Proves the sender's identity and that the message was not changed.
- Created by signing a hash of the message with the sender's **private key**.
- Verified using the sender's **public key**.

> 💡 *Example*:
> You sign a document with your private key → receiver verifies with your public key → confirms:
> 1. It came from you (Authentication)
> 2. It was not modified (Integrity)
> 3. You cannot deny signing it (Non-repudiation)

---

## 🔑 Key Takeaways
- Encoding ≠ Encryption ≠ Hashing.
- Hashing = integrity / one-way.
- Symmetric = fast, one key.
- Asymmetric = public + private keys.
- Digital signatures = private key signs, public key verifies.

---

---

## 🎯 Purpose of Each Concept (Security Goals)

Understanding **why** we use each technique and which security goal it serves:

- **Encoding** 🏷️
  - **Purpose**: Change data format so it can be safely transmitted or stored (compatibility).
  - **Security goal**: ❌ Does **NOT** provide security on its own.
  - *Example*: Base64 lets you send binary/images inside text protocols like email or JSON.

- **Encryption** 🔐
  - **Purpose**: Hide data so only authorized users with the correct key can read it.
  - **Security goal**: ✅ **Confidentiality**.
  - *Example*: Encrypting a file or HTTPS traffic so attackers cannot read it.

- **Hashing** 🧬
  - **Purpose**: Create a fixed fingerprint of data to verify it has not been changed, or to safely store passwords.
  - **Security goal**: ✅ **Integrity** (and helps protect password **Confidentiality** because it is one-way).
  - *Example*: Checking file hashes before/after download, or storing salted password hashes.

- **Digital Signatures** ✍️
  - **Purpose**: Prove who sent the message and that it was not modified.
  - **Security goal**: ✅ **Authentication + Integrity + Non-repudiation** (sender cannot deny sending it).
  - *Example*: Signed software updates or signed emails/documents.

### 📊 Quick Summary Table

| Concept | Main Purpose | Security Goal (CIA / AAA) | Reversible? |
|---|---|---|---|
| Encoding 🏷️ | Data format / transport | ❌ No direct security | ✅ Yes (anyone) |
| Hashing 🧬 | Fingerprint / verify integrity | Integrity (+ password safety) | ❌ No (one-way) |
| Encryption 🔐 | Hide data | Confidentiality | ✅ Yes (with key) |
| Digital Signature ✍️ | Prove sender & integrity | Authentication + Integrity | Uses hashing + keys |

---

> ✅ *Note*: These are my own summarized notes for educational purposes only.
