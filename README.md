# 🔐 Random Password Generator (Beginner-Friendly Python Project)

This is a simple and beginner-friendly **Random Password Generator** built using Python.  
It creates strong, secure passwords by randomly selecting characters from digits, lowercase letters, uppercase letters, and symbols.  
The code is written using **only basic Python concepts**—loops, lists, functions, and simple swapping—making it easy for beginners to understand.

---

## ✅ Features

- Generates a **12-character strong password**
- Includes:
  - ✔️ At least 1 digit  
  - ✔️ At least 1 lowercase letter  
  - ✔️ At least 1 uppercase letter  
  - ✔️ At least 1 special symbol  
- Uses **manual shuffling logic** (no advanced built-ins)
- Fully customizable password length
- Perfect for **beginners learning Python basics**

---

## 📌 How It Works

1. Characters are divided into 4 lists:
   - Digits (0–9)
   - Lowercase letters (a–z)
   - Uppercase letters (A–Z)
   - Symbols (@, #, $, %, etc.)

2. The program picks **one character from each list** to guarantee password strength.

3. Remaining characters are selected randomly from the combined list.

4. A **manual shuffling algorithm** swaps characters to avoid predictable patterns.

5. The final shuffled characters are joined to form a secure password.

---

## 🧠 Concepts Used

- Lists  
- Loops (`for`, `while`)  
- Functions  
- Random module (`random.choice`, `random.randint`)  
- String building  
- Manual swapping (shuffling logic)

---

🚀 How to Run the code

-Install Python

-Save the code in a file (example: password_generator.py)

Run: python password_generator.py

