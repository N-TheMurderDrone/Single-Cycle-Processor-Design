class RegisterFile:

    def __init__(self):

        self.registers = {
            "t0":0,
            "t1":0,
            "t2":0,
            "t3":0,
            "t4":0,
            "t5":0,
            "t6":0
        }

    def read(self, reg):
        return self.registers[reg]

    def write(self, reg, value):
        self.registers[reg] = value

    def dump(self):
        return self.registers