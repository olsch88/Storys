from functools import cache

def eni(n: int, exp: int, module: int) -> int:
    score = 1
    remainders = []
    for _ in range(exp):
        remainder = (score * n) % module
        remainders.insert(0, remainder)
        score = remainder
    return int(str.join("", [str(x) for x in remainders]))

@cache
def eni_limit5(n: int, exp: int, module: int) -> int:
    score = 1
    remainders = []
    for _ in range(exp):
        remainder = (score * n) % module
        remainders.insert(0, remainder)
        score = remainder
    
    return int(str.join("", [str(x) for x in remainders[:5]]))


def tests():
    assert eni(2, 4, 5) == 1342
    assert eni(3, 6, 16) == 9311193
    assert eni(5, 6, 15) == 105105105
    assert square_and_multiply(2, 7, 5) == 3
    assert square_and_multiply(3, 8, 16) == 1
    assert enie_s_q(2,7,5)==34213
    assert enie_s_q(3,8,16) == 111931
    assert solve_part2(read_lines("s1_p2_example.txt")) == 11051340
    assert solve_part2(read_lines("s1_p2_example2.txt")) == 1507702060886
    assert enie_sum(2,7,5)==19
    assert enie_sum(3,8,16)==48
    assert solve_part3(read_lines("s1_p3_example.txt")) == 3279640
    assert solve_part3(read_lines("s1_p3_example2.txt")) == 7276515438396 

def read_lines(filename: str) -> list[str]:
    with open(filename, "r") as f:
        lines = [line.strip() for line in f.readlines()]
    notes = []
    for line in lines:
        note = {}
        parts = line.split(" ")
        for part in parts:
            key, value = part.split("=")
            note[key] = int(value)
        notes.append(note)
    return notes

def square_and_multiply(n: int, exp: int, module: int) -> int:
    result = 1
    base = n % module
    remainder_list = []
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % module
        base = (base * base) % module
    
        remainder_list.insert(0, base)
        exp //= 2
    
    return   result



def enie_s_q(n:int, exp:int, module:int) -> int:
    remainders = []
    for x in range(5):
        remainders.append(square_and_multiply(n, exp-x, module))
        
    return int(str.join("", [str(x) for x in remainders]))

def enie_sum(n:int, exp:int, module:int) -> int:
    sum=0
    for x in range(exp):
        sum+=(square_and_multiply(n, exp-x, module))
        
    return sum



def solve_part1(notes: list[dict]) -> int:
    max_value = 0
    for note in notes:
        value = (
            eni(note["A"], note["X"], note["M"])
            + eni(note["B"], note["Y"], note["M"])
            + eni(note["C"], note["Z"], note["M"])
        )
        if value > max_value:
            max_value = value
    return max_value

def solve_part2(notes: list[dict]) -> int:
    max_value = 0
    for note in notes:
        value = (
            enie_s_q(note["A"], note["X"], note["M"])
            + enie_s_q(note["B"], note["Y"], note["M"])
            + enie_s_q(note["C"], note["Z"], note["M"])
        )
        if value > max_value:
            max_value = value
    return max_value

def solve_part3(notes: list[dict]) -> int:
    max_value = 0
    for note in notes:
        value = (
            enie_sum(note["A"], note["X"], note["M"])
            + enie_sum(note["B"], note["Y"], note["M"])
            + enie_sum(note["C"], note["Z"], note["M"])
        )
        if value > max_value:
            max_value = value
    return max_value


if __name__ == "__main__":
    tests()
    # print(read_lines("s1_p1_example.txt"))
    # print(square_and_multiply(8,8,12))
    # eni(13, 22,16)
    # print(square_and_multiply(13,22,16))
    # print(solve_part1(read_lines("s1_p1_input.txt")))
    print(solve_part2(read_lines("s1_p2_input.txt")))
