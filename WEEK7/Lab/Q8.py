def find_youngest(yng_ppl):
    youngest = ""

    for key in yng_ppl:
        if yng_ppl[key] == min(yng_ppl.values()):
            youngest += key

    return youngest

young = {"Emma":71, "Jack":45, "Olivia":82, "Liam":39}
print(find_youngest(young))