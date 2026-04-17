from instruction_memory import InstructionMemory
from cpu import CPU

# Inputs
A = 1
B = 1
C = 0
D = 1

im = InstructionMemory()

cpu = CPU(im.get_program())

# Initialize registers
cpu.reg.write("t0", A)
cpu.reg.write("t1", B)
cpu.reg.write("t2", C)
cpu.reg.write("t3", D)

cpu.run()

print("\nFinal Output Y =", cpu.reg.read("t0"))