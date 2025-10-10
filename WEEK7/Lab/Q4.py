def get_names(techid_dict):
    names = []

    for key in techid_dict:
        names.append(techid_dict[key])
        
    return names

dict = {"01475":"Steve", "87469":"Alice", "654123":"Bob"}

print(get_names(dict))