def letter_count(countletter):
    output = {}

    for i in range(len(countletter)):
        if countletter[i] in output:
            output[countletter[i]] += 1
        else:
            output[countletter[i]] = 1
    return output

print(letter_count("hello"))