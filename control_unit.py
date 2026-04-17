class ControlUnit:

    def decode(self, instruction):

        opcode, rd, rs1, rs2, invert = instruction

        control = {
            "ALUop": opcode,
            "invert": invert,
            "RegWrite": 1
        }

        return control