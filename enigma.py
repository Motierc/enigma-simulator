from copy import deepcopy
import random
LETTERS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
class reflector:
    def __init__(self, name:str, wiring:list[str]):
        self.name = name
        self.wiring = wiring
    def use(self, val: str):
        return self.wiring[LETTERS.index(val.upper())]
    def show(self):
        ret_str = ""
        for let in self.wiring:
            ret_str += let
        return ret_str

class rotor(reflector):
    def __init__(self, name:str, wiring:list[str], notch: str, initial_rot: int) -> None:
        super().__init__(name, wiring)
        self.notch = self.wiring.index(notch)
        self.rot = initial_rot
    def use_forwards(self, val:str) -> str:
        val = self.wiring[(LETTERS.index(val) + self.rot)%26]
        return self.wiring[(LETTERS.index(val) - self.rot)%26]
    def use_backwards(self, val: str) -> str:
        val = LETTERS[(self.wiring.index(val) + self.rot)%26]
        return LETTERS[(self.wiring.index(val) - self.rot)%26]
    def inc(self) -> bool:
        #print(f"{self.name} rotated!")
        ret = False
        if self.rot == self.notch:
            ret = True
        self.rot = (self.rot+1)%26
        return ret
    def set_rot(self, val: int): self.rot = val

class plugboard:
    def __init__(self, connections: list[list[str]]): # [["A", "B"], ["C", "D"]]
        self.wiring = deepcopy(LETTERS)
        for connection in connections:
            let1, let2 = connection[0].upper(), connection[1].upper()
            self.wiring[self.wiring.index(let2)], self.wiring[self.wiring.index(let1)] = let1, let2

    def use(self, val: str):
        return LETTERS[self.wiring.index(val.upper())]
    
    def show(self):
        ret_str = ""
        for let in self.wiring:
            ret_str+=let
        return ret_str

class enigma:
    def __init__(self, board: plugboard, refl: reflector, *rotors: rotor):
        self.plugboard = board
        self.reflector = refl
        self.rotors = rotors
    def use_let(self, val: str):
        for rot in self.rotors:
            if not rot.inc():
                break
        
        val = val.upper()
        val = self.plugboard.use(val)
        for rot in self.rotors:
            val = rot.use_forwards(val)
        val = self.reflector.use(val)
        for rot in reversed(self.rotors):
            val = rot.use_backwards(val)
        val = self.plugboard.use(val)

        return val
    
    def use(self, val: str):
        ret_str = ""
        for let in val:
            if let.upper() in LETTERS:
                ret_str += self.use_let(let)
            else: ret_str += let
        return ret_str

I = rotor("I", ["E", "K", "M", "F", "L", "G", "D", "Q", "V", "Z", "N", "T", "O", "W", "Y", "H", "X", "U", "S", "P", "A", "I", "B", "R", "C", "J"], "Y", 0)
II = rotor("II", ["A", "J", "D", "K", "S", "I", "R", "U", "X", "B", "L", "H", "W", "T", "M", "C", "Q", "G", "Z", "N", "P", "Y", "F", "V", "O", "E"], "M", 0)
III = rotor("III", ["B", "D", "F", "H", "J", "L", "C", "P", "R", "T", "X", "V", "Z", "N", "Y", "E", "I", "W", "G", "A", "K", "M", "U", "S", "Q", "O"], "D", 0)
IV = rotor("IV", ["E", "S", "O", "V", "P", "Z", "J", "A", "Y", "Q", "U", "I", "R", "H", "X", "L", "N", "F", "T", "G", "K", "D", "C", "M", "W", "B"], "R", 0)
V = rotor("V", ["V", "Z", "B", "R", "G", "I", "T", "Y", "U", "P", "S", "D", "N", "H", "L", "X", "A", "W", "M", "J", "Q", "O", "F", "E", "C", "K"], "H", 0)
UKW_A = reflector("UKW-A", ["E", "J", "M", "Z", "A", "L", "Y", "X", "V", "B", "W", "F", "C", "R", "Q", "U", "O", "N", "T", "S", "P", "I", "K", "H", "G", "D"])
UKW_B = reflector("UKW-B", ["Y", "R", "U", "H", "Q", "S", "L", "D", "P", "X", "N", "G", "O", "K", "M", "I", "E", "B", "F", "Z", "C", "W", "V", "J", "A", "T"])
UKW_C = reflector("UKW-C", ["F", "V", "P", "J", "I", "A", "O", "Y", "E", "D", "R", "Z", "X", "W", "G", "C", "T", "K", "U", "Q", "S", "B", "N", "M", "H", "L"])

rotors = [I, II, III, IV, V]
reflectors = [UKW_A, UKW_B, UKW_C]
inp = ""
while not inp in ["1", "2", "3"]:
    inp = input("Which Enigma do you want to use?\n1) Basic\n2) Historical Enigma I (with random settings)\n3) Advanced\n>> ")
print()
if inp=="1":
    to_use = enigma(plugboard([["A", "A"]]), UKW_B, I, II, III)

elif inp == "2":
    random.shuffle(rotors)
    for r in rotors:
        r.set_rot(random.randint(0,25))
    plugs = deepcopy(LETTERS)
    random.shuffle(plugs)
    combs = []
    for _ in range(10):
        combs.append([plugs.pop(), plugs.pop()])
    plug = plugboard(combs)
    print(f"Current Enigma specs:")
    print(f"Plugboard combination: {plug.show()}")
    print(f"Fastest rotor is '{rotors[0].name}'\n\tCombination: {rotors[0].show()}\n\tNotch: {rotors[0].wiring[rotors[0].notch]}\n\tInitial Rotatation: {rotors[0].rot}")
    print(f"Second fastest rotor is '{rotors[1].name}'\n\tCombination: {rotors[1].show()}\n\tNotch: {rotors[1].wiring[rotors[1].notch]}\n\tInitial Rotatation: {rotors[1].rot}")
    print(f"Third fastest rotor is '{rotors[2].name}'\n\tCombination: {rotors[2].show()}\n\tNotch: {rotors[2].wiring[rotors[2].notch]}\n\tInitial Rotatation: {rotors[2].rot}")
    input(f"Reflector is UKW-B, with combination: {UKW_B.show()}\n")
    to_use = enigma(plug, UKW_B, rotors[0], rotors[1], rotors[2])

elif inp == "3":
    rotor_count = 0
    while rotor_count < 1:
        rotor_count = int(input("How many rotors do you want (1 minimum): "))
    rotors_to_use = []
    for i in range(rotor_count):
        inp = -1
        while inp < 1 or inp > 5:
            inp = int(input(f"\nWhich type of rotor do you want for position [{i+1}/{rotor_count}] (enter the appropriate number)?\n1) I\n2) II\n3) III\n4) IV\n5) V\n>> "))
        rot = -1
        while rot < 0 or rot > 25:
            rot = int(input("What should the starting rotation be (0-25 inclusive)? "))
        rotors_to_use.append(rotors[inp-1])
        rotors_to_use[-1].set_rot(rot)
    inp = -1
    while inp < 1 or inp > 3:
        inp = int(input("\nWhich reflector do you want to use?\n1) UKW-A (pre-WWII)\n2) UKW-B (standard for WWII)\n3) UKW-C (used temporarily during WWII)\n>> "))
    reflector_to_use = reflectors[inp-1]
    inp = "1"
    while (not inp.replace(" ", "").isalpha() or len(inp.replace(" ", "")) != len(set(inp.replace(" ", "")))) and inp != "":
        #print((not inp.replace(" ", "").isalpha() or len(inp.replace(" ", "")) != len(set(inp.replace(" ", "")))))
        inp = input("\nFor the plugboard, enter the letters you wish to swap. Do not repeat letters. Type nothing to leave plugboard empty. (E.g. 'AR QS' would swap A and R & Q and S)\n>> ")
    if inp == "": plug = plugboard([["A", "A"]])
    else:
        combs = []
        inp = inp.split(" ")
        for i in inp:
            combs.append([i[0], i[1]])
        plug = plugboard(combs)
    to_use = enigma(plug, reflector_to_use, *rotors_to_use)

print("\n\nWhat do you want to pass through enigma?")
inp = input()
print("\nResult:")
print(to_use.use(inp))
    