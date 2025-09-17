from typing import List

def insert(data, s: str) -> None:
    if s == "":
        return
    if len(s) == 1:
        if s in data:
            data[s][1] = True
        else:
            data[s] = [{}, True]
    else:
        if s[0] in data:
            insert(data[s[0]][0], s[1:])
        else:
            data[s[0]] = [{}, False]
            insert(data[s[0]][0], s[1:])
            

def count_words(data) -> int:
    if not data:
        return 0
    count = 0
    for key, value in data.items():
        if value[1]:
            count += 1
        count += count_words(value[0])
    return count



def contains(data, s: str) -> bool:
    if not s:
        return False
    if s[0] not in data:
        return False
    if len(s) == 1:
        return data[s[0]][1]
    return contains(data[s[0]][0], s[1:])


def height(data) -> int:
    if not data:
        return 0
    max_height = 0
    for key, value in data.items():
        max_height = max(max_height, height(value[0]))
    return max_height + 1
    

def count_from_prefix(data, prefix: str) -> int:
    for char in prefix:
        if char not in data:
            return 0
        data = data[char][0]

    count = 0
    stack = [data]

    while stack:
        current = stack.pop()
        for key, value in current.items():
            if value[1]:
                count += 1
            stack.append(value[0])

    return count


    

def get_suggestions(data, prefix: str) -> List[str]:
    stack = [(data, prefix)]
    suggestions = []

    while stack:
        node, current_word = stack.pop()

        for char, (child, is_end) in node.items():
            next_word = current_word + char
            if is_end:
                suggestions.append(next_word)
            stack.append((child, next_word))

    return suggestions


    




    

    
