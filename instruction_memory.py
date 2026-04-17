class InstructionMemory:

    def __init__(self):

        self.instructions = [
            ("AND", "t4", "t0", "t1", 0),
            ("AND", "t6", "t2", "t3", 1),  # (~C) & D
            ("OR", "t0", "t4", "t6", 0)
        ]

    def get_program(self):
        return self.instructions