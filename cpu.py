from alu import ALU
from register_file import RegisterFile
from control_unit import ControlUnit

class CPU:

    def __init__(self, program):

        self.alu = ALU()
        self.reg = RegisterFile()
        self.control = ControlUnit()
        self.program = program

    def run(self):

        for instr in self.program:

            print("\nExecuting:", instr)

            # Decode
            control = self.control.decode(instr)

            opcode, rd, rs1, rs2, inv = instr

            a = self.reg.read(rs1)
            b = self.reg.read(rs2)

            # Execute
            result = self.alu.execute(
                control["ALUop"],
                a,
                b,
                control["invert"]
            )

            # Write Back
            if control["RegWrite"]:
                self.reg.write(rd, result)

            # Print trace
            print("Control:", control)
            print("Registers:", self.reg.dump())