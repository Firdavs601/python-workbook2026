def first_unique_char(text: str) -> str | None:
    letters = {}
    for i in text:
        letters[i] = letters.get(i,0)+1
    for k,v in letters.items():
        if v == 1:
            return k
    return None



#Нужно посчитать первый неповторяющееся символ
#посчитать все символы 
#вывисте первий





if  __name__ == "__main__":
    print(first_unique_char("leetcode"))  # 'l'
    print(first_unique_char("loveleetcode"))  # 'v'
    print(first_unique_char("aabbcc"))  # None
    print(first_unique_char("abcab"))  # 'c'
    print(first_unique_char("a"))  # 'a'
    print(first_unique_char(""))  # None
