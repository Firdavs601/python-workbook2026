def count_words(text):
    counts = {}
    words = text.lower().split()
    
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
            
    return counts

def unique_words(text):
    counts = count_words(text)
    res = []
    
    for word, count in counts.items():
        if count == 1:
            res.append(word)
            
    return sorted(res)
