Single Cycle Processor Simulation

This project simulates a simple 32-bit single cycle processor that supports:

AND
OR
Input inversion for NOT functionality

The processor evaluates the Boolean expression:

Y = A·B + C'·D

Program Instructions:

1. and t4, t0, t1
2. and t6, t2, t3 (with inversion of C)
3. or t0, t4, t6

How to run:

python main.py

Output includes:

Instruction execution trace
Control signals
Register values
Final result Y