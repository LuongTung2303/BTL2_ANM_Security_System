# 🔐 Encryption Project

This project implements and analyzes **three classical encryption methods**:  
1. **Caesar Cipher** – simple substitution cipher  
2. **Rail Fence Cipher** – transposition cipher  
3. **Hybrid Cipher** – a combination of Caesar and Rail Fence  

It allows you to **encrypt, decrypt, and analyze ciphertexts** to recover the original plaintext and encryption keys.

---

## 📁 Project Structure

encryption_project/
│
├── README.md
├── requirements.txt
├── main.py
│
├── data/
│ ├── plaintexts/
│ │ ├── sample1.txt
│ │ ├── sample2.txt
│ │ └── long_text.txt
│ └── ciphertexts/
│   ├── cesar_encrypted.txt
│   ├── railfence_encrypted.txt
│   └── hybrid_encrypted.txt
│
├── src/
│ ├── init.py
│ ├── cesar.py
│ ├── railfence.py
│ ├── hybrid.py
│ ├── analysis.py
│ └── utils.py
│
└── tests/
├── test_cesar.py
├── test_railfence.py
├── test_hybrid.py
└── test_analysis.py

---

## 🚀 Features

- **Caesar Cipher**
  - Implements encryption and decryption with a fixed integer key.
  - Supports UTF-8 text input.

- **Rail Fence Cipher**
  - Implements encryption and decryption with configurable number of rails.

- **Hybrid Cipher**
  - Combines Caesar Cipher followed by Rail Fence Cipher.
  - Allows layered encryption/decryption.

- **Analysis Tools**
  - Brute-force attack to find the Caesar key.
  - Rail Fence key guessing using word frequency and pattern analysis.

---

## ⚙️ Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/encryption_project.git
   cd encryption_project

2. (Optional) Create a virtual environment:
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate

3. Install dependencies:

    pip install -r requirements.txt

## ▶️ Usage

    Run the main script: python main.py
