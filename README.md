# Banking Program

A simple command-line banking menu simulator written in Python. The balance starts at $0 and is kept in memory while the program runs.

## Requirements

- Python 3

## Run

```bash
python banking_program.py
```

## Usage

Choose an option from the menu by entering its number:

1. Show Balance - displays the current balance.
2. Deposit - adds an amount to the balance. Negative amounts are rejected.
3. Withdraw - subtracts an amount from the balance.
4. Exit - closes the program.

Invalid menu choices print an error message and show the menu again.

## Notes

This project is for learning purposes only. It is not connected to a real bank, stores nothing on disk, and the balance resets every time the program starts.
