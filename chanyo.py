def ccwriting(character):
    filename = character["name"] + ".chan"

    with open(filename, "w") as file:
        file.write(f"{character['name']}'s character file!!\n\n")
        file.write("========\n\n")

        file.write(f"Name: {character['name']}\n\n")
        file.write(f"Age: {character['age']}\n\n")

        file.write("Traits:\n")

        for trait in character["traits"]:
            file.write(f"- {trait}\n")

# the parser! now its seperate from loadfiles(), which i think is pretty good.
def ccparsing(lines):
     
    savedfile = { # generic and python readable
        "name": "",
        "age": 0,
        "traits": []
    }

    readingtraits = False # i dont believe we are reading the traits no

    for line in lines:
        line = line.strip() # STRIP them apart baby (sorry)

        if line.startswith("Name: "):
            savedfile["name"] = line[6:] # remove 'Name: ' (yes and the space)

        elif line.startswith("Age: "):
            savedfile["age"] = int(line[5:]) # same here

        elif line == "Traits:":
            readingtraits = True # we are reading the traits now!

        elif readingtraits and line.startswith("- "): 
            savedfile["traits"].append(line[2:]) # to the saved file, locate the traits list, and append this line after removing '- '

    if not savedfile["name"]:
        raise ValueError("missing character name") # fuuuuuu

    return savedfile
