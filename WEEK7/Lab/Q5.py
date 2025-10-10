def find_oldest(old_ppl):
    oldest = ""

    for key in old_ppl:
        if old_ppl[key] == max(old_ppl.values()):
            oldest += key

    return oldest

old = {"Emma":71, "Jack":45, "Olivia":82, "Liam":39}
print(find_oldest(old))

