def count_repetitions(elements):
    
    counts = {}
    for element in elements:
        if element in counts:
            counts[element] += 1
        else:
            counts[element] = 1
    return counts

print(count_repetitions(["cat", "dog", "cat", "cow", "cow", "cow"]))


