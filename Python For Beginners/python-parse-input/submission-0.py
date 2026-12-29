from typing import List

def read_integers() -> List[int]:
    user_input = input("")
    list_integers = user_input.split(",")
    nums = []
    for l in list_integers:
        nums.append(int(l))
    return nums

    
        


# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
