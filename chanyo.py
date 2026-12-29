def savefiles():
    for f in files:
        filename = f["name"] + ".chan"

        with open(filename, "w") as file:
            file.write(f"{f['name']}'s character file!!\n\n") # no need for concatenation now
            file.write("========\n\n")

            file.write(f"Name: {f['name']}\n\n")
            file.write(f"Age: {f['age']}\n\n")

            file.write("Traits:\n")

            for trait in f["traits"]:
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

# loading the files and making them accessible in variables AND THEY ARE SPECIAL THEYRE SPECIAL NOW
def loadfiles():
    chanfiles = glob.glob("*.chan")

    if not chanfiles:
        print("no .chan file found yet, you should make one!")
        return

    for filename in chanfiles:
        try:
            with open(filename, "r") as file:
                lines = file.readlines()

            savedfile = ccparsing(lines) # well yeah i mean we just reduced the entire thing into a seperate function making my life easier so
            files.append(savedfile)

        except (ValueError, OSError) as error:
            print("could not load", filename, "-", error, ":(")

