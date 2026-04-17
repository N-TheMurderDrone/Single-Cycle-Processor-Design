class ALU:

    def execute(self, op, a, b, invert=False):

        # Invert input B if control signal says so
        if invert:
            b = ~b & 1   # keep it 1-bit logic

        if op == "AND":
            result = a & b

        elif op == "OR":
            result = a | b

        else:
            raise ValueError("Unsupported ALU operation")

        return result