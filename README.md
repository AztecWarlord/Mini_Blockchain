# Mini Blockchain (Python)

This project contains a single Python script, `Mini_Blockchain.py`, built to help you grasp the core ideas behind blockchain technology.

## Purpose

This is an educational mini implementation, not a production blockchain.
Its goal is to demonstrate how blockchain fundamentals work in a simple and readable way.

## What the script demonstrates

- Blocks linked by hashes (`previous_hash`)
- SHA-256 hashing of block contents
- Basic Proof of Work (mining with a difficulty target)
- Transactions and pending transaction pool
- Mining rewards (coinbase transaction)
- Chain validation rules:
  - Hash integrity
  - Correct block linkage
  - Proof-of-Work requirement
- Tamper detection (changing old data makes the chain invalid)

## File in this project

- `Mini_Blockchain.py`: Implements `Transaction`, `Block`, and `Blockchain` classes and runs a demo in `__main__`.

## How to run

From this folder, run:

```bash
python3 Mini_Blockchain.py
```

The demo will:

1. Queue and mine multiple blocks
2. Show balances for sample users
3. Print the blockchain
4. Validate the chain
5. Tamper with a past transaction and show validation failure

## Learning note

Use this project to understand the concept of blockchain technology: data immutability through hashing, chain structure, and why tampering is detectable.