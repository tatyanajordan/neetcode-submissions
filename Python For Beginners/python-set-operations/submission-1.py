from typing import List

def count_unique_words(words: List[str]) -> int:
    make_set = set(words)
    for element in make_set:
         return len(make_set)
    if List == None:
        return 0
    return len(make_set)


    

# do not modify code below this line
print(count_unique_words(["hello", "world", "hello", "goodbye"]))
print(count_unique_words(["hello", "world", "i", "am", "world"]))
print(count_unique_words(["hello", "hello", "hello"]))
print(count_unique_words([]))
