#!/usr/bin/python3

def array_of_names(names: dict[str,str]) -> list[str]:
    lst_names = []
    for key, value in names.items():
        lst_names.append((key.capitalize()) + " " + value.capitalize())

    return (lst_names)




persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}

print(array_of_names(persons))