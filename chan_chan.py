from time import sleep
import glob # LMAO
import getpass # for an easter egg
from pathlib import Path # another new thing im adding. i dont want to mess with os, so google said this should work...

# on v2.2

# repurposed from my file simulator thingamajig

# saving the files SEPERATELY!!!!!!!!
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

# main program

print(r""" 

░█████╗░██╗░░██╗░█████╗░███╗░░██╗░░░░░░░█████╗░██╗░░██╗░█████╗░███╗░░██╗
██╔══██╗██║░░██║██╔══██╗████╗░██║░░░░░░██╔══██╗██║░░██║██╔══██╗████╗░██║
██║░░╚═╝███████║███████║██╔██╗██║█████╗██║░░╚═╝███████║███████║██╔██╗██║
██║░░██╗██╔══██║██╔══██║██║╚████║╚════╝██║░░██╗██╔══██║██╔══██║██║╚████║
╚█████╔╝██║░░██║██║░░██║██║░╚███║░░░░░░╚█████╔╝██║░░██║██║░░██║██║░╚███║
░╚════╝░╚═╝░░╚═╝╚═╝░░╚═╝╚═╝░░╚══╝░░░░░░░╚════╝░╚═╝░░╚═╝╚═╝░░╚═╝╚═╝░░╚══╝

""") # required

files = []
loadfiles()

print("Chan-chan: to save anyone to their own special '.chan' file <3 (v2.0)")
print()
print("loading Chan-chan...") # pos kept pissing me off during the making of this pos

while True: # nice menu huh
    sleep(2)

    print("total files:", len(files))

    print("""        1. add new .chan file 
        2. view all .chan files
        3. search for a .chan file
        4. delete a .chan file
        5. rewrite a .chan file
        6. exit
        7. info""") # 8 spaces after 1.

    choice = input("choose 1-7: ")
    print()

    if choice not in ["1", "2", "3", "4", "5", "6", "7", "i love you"]:
        print("invalid input, please enter a number 1-7")
        continue

    if choice == "1": # asks for all the content info whatever needed
        name = input("character name: ")

        try:
            age = int(input("character age: "))
        except ValueError:
            print("age must be a number!")
            continue

        if name.lower() == "chan-chan":
            print("Chan-chan is honoured! but you should try someone else :) ")
            continue

        # collecting as many traits as the user wants
        traits = []

        print("enter character traits (leave blank to finish):")

        while True:
            trait = input("- ")

            if trait == "":
                break

            traits.append(trait)

        character = { # organises it nicely with the variables
            "name": name,
            "age": age,
            "traits": traits
        }

        files.append(character)
        savefiles()
        print(".chan file added!")
        print()

    elif choice == "2":
        if len(files) == 0:
            print("no .chan files yet. :( you should make one!")
            print()
        else:
             print("--- CHARACTER FILES ---")
             print()

        for f in files:
            print(f"{f['name']} | Age: {f['age']} | {len(f['traits'])} traits") # more info when viewing characters, felt it was emptier during testing

        print()


    elif choice == "3":
        filename = input("enter character name to search: ")

        found = False

        if filename.lower() == "chan-chan":
            print("\n--- secret file opened! ---")
            print("name: Chan-chan!\nage: forever <3 (born 2026)\ntraits: super kawaii!")
            print()
            found = True

        for f in files:
            if f["name"].lower() == filename.lower():
                print("\n--- file opened ---")
                print("name:", f["name"])
                print("age:", f["age"])
                print("traits:")

                for trait in f["traits"]:
                    print("-", trait)

                print()
                found = True
                break

        if not found:
            print(".chan file not found. :(")
            print()

    elif choice == "4":
        filename = input("enter character to delete: ")

        found = False

        for f in files:
            if f["name"].lower() == filename.lower():

                confirm = input("are you sure? type 'yes i do': ")

                if confirm.lower() != "yes i do":
                    print("deletion cancelled")
                    print()
                    found = True 
                    break

                filename = f["name"] + ".chan"

                files.remove(f)
                Path(filename).unlink()

                print("file deleted successfully.")
                print()
                found = True
                break

        if not found:
            print("file not found. :(")
            print()

    elif choice == "5":
        filename = input("enter character to edit details of: ")

        found = False

        for f in files:
            if f["name"].lower() == filename.lower():

                found = True

                print("current content:", f["name"], f["age"])
                print("traits:")

                for trait in f["traits"]:
                    print("-", trait)

                changeitem = input("what do you want to change? (name, age, traits): ").lower()

                if changeitem == "name":
                    oldfilename = f["name"] + ".chan"
                    newname = input("new name: ")

                    if newname.lower() == f["name"].lower():
                        print("that's already their name! this might cause a problem with files if you force it.")
                        break

                    if newname.lower() == "chan-chan":
                        print("Chan-chan is honoured! but you should try someone else :)")
                        break

                    f["name"] = newname
                    savefiles()

                    Path(oldfilename).unlink() # delete original after replacement

                elif changeitem == "age":
                    try:
                        f["age"] = int(input("new age: "))
                    except ValueError:
                        print("age must be a number!")
                        break

                elif changeitem == "traits":
                    newtraits = []

                    print("enter replacement traits (leave blank to finish):")

                    while True:
                        trait = input("- ")

                        if trait == "":
                            break

                        newtraits.append(trait)

                    f["traits"] = newtraits

                else:
                    print("invalid category!")
                    break

                savefiles()
                print("file updated!")
                print()
                print("now its:", f["name"], f["age"])
                print("traits:")

                for trait in f["traits"]:
                    print("-", trait)

                print()
                break

        if not found:
            print("file not found. :(")
            print()

    elif choice == "6":
        savefiles() # final backup
        print("bye bye!! Chan-chan and the others are waiting for you!")
        sleep(2)
        break

    elif choice == "7":
        print("hello!! welcome to Chan-chan's info section!")
        sleep(1)
        print()

        print("=== WHAT IS CHAN-CHAN? ===")
        print("Chan-chan is a small character file manager!")
        print("it allows you to create, view, search, edit and delete character files.")
        sleep(2)
        print()

        print("=== CHARACTER FILES ===")
        print("each character is saved in their own '.chan' file!")
        print("how kawaii!~ ne?")
        print("these are essentially customised text files, so you can even")
        print("open them in your file explorer and read or edit them yourself.")
        sleep(2)
        print()

        print("=== THE .CHAN FORMAT ===")
        print("Chan-chan uses its own little file format to store character information.")
        print("each file contains a name, an age, and a list of traits.")
        print("traits can be anything you want! they don't necessarily have to be")
        print("personality traits. you can include lore, descriptions, or short explanations.")
        sleep(2)
        print()

        print("=== SEARCHING ===")
        print("you can search for characters by name using option 3.")
        print("searches are not case-sensitive!")
        print("for example, searching 'cHaN-cHaN' will still find Chan-chan.")
        sleep(2)
        print()

        print("=== LIMITATIONS ===")
        print("Chan-chan is still a little silly and isn't particularly good")
        print("at handling human errors. invalid or incorrectly formatted files")
        print("may cause problems.")
        print("please be nice to your .chan files. >_<")
        sleep(2)
        print()

        print("=== IMPORTANT INFORMATION ===")
        print("Chan-chan has no gender, as Chan-chan doesn't give a shit.")
        print()

    elif choice == "i love you":
        thisissoddlc = getpass.getuser()

        print("...")
        sleep(2)
        print("awh. that's...")
        sleep(2)
        print("...so sweet.")
        sleep(2)
        print("but ive taken something from you.")
        sleep(2)

        revealwhatssoddlc = input("would you like to see? (yes/no): ").lower()
        if revealwhatssoddlc == "yes":
            print(f"cute os username, {thisissoddlc}.")
        else:
            print("hah, it wasn't a real choice anyway.")
            sleep(2)
            print(f"cute os username, {thisissoddlc}.")

        sleep(2)
        print("sleep tight, my love. Chan-chan will never forget you.")

    else:
        print("invalid choice, please select 1-7")
        print()