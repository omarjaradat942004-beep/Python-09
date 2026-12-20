#!/usr/bin/python3

def find_the_redheads(family_members: dict[str,str]) -> list[str]:

    redheads = filter(lambda hair:hair[1] == "red", family_members.items())
    redheads_lst = [red[0] for red in list(redheads)]
    return (list(redheads_lst))






dupont_family = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}

print(find_the_redheads(dupont_family))