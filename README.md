# Chan-chan: to save people to their own special `.chan` file <3 v2.1!

Reused parts from my older [python file system simulator](https://github.com/pnuggie/python-file-system-simulator) to make this.

It's very much still in development. However, I've made some improvements to the way character information is stored, moving away from the original pipe-separated format. Oh, and traits are better. Pics at the bottom!

## About ^_^

Chan-chan is a small Python command-line program that lets you create, view, search, edit and delete character files using a custom `.chan` file extension.

It started as a joke after accidentally typing `.chan` instead of `-chan`. I am a loser, you see. But I would *never* stoop to those losercore playlist levels of loserism. Nonetheless, please enjoy!

**Warning**: swearing. Haha.
              
| Version | Changes |  
|---|---|
| v1.0 | Original character file simulator using pipe-separated storage. |
| v2.0 | Introduced a custom `.chan` text format, individual trait lists, a reader/writer, improved editing, and a compact character overview. |
| v2.1 | Added an easter egg: type `i love you` in the main menu to see what happens! |

## Features!

- Create individual `.chan` character files!
- View saved characters in a compact overview, including their age and number of traits.
- Search for characters by name (case-iNsEnSiTiVe!).
- Edit character names, ages, and individual traits.
- Add multiple traits to a character, in bullet points!
- Delete character files (with more than just y/n, makes it more deliberate and hopefully less error-prone).
- Automatically load previously saved characters when the program starts.
- Store character information using a custom, human-readable file format.

### Easter eggs...

1. Type `i love you` in the main menu.
2. Name a character `chan-chan`.
3. Search for `chan-chan`.

## What Chan-chan needs to run...

- Python 3 (No external packages required!)

### How to run

- Download or clone this repository.
- Make sure Python 3 is installed pls pls pls.
- Run the Python file from your terminal:

```bash
python chan_chan.py
```

Or `py` if it doesn't work for whatever reason.

- Follow the menu options!

## The `.chan` file format

Each character is stored in a separate `.chan` file. These files use a custom plain-text format developed specifically for this project.

Each file currently stores:

- Name
- Age
- Traits (stored as individual entries in a list)

For example:

```text
Clara's character file!!

========

Name: Clara

Age: 28

Traits:
- happy
- blonde
- green
```

The program has its own reader and writer for this format. When saving, Python dictionaries and lists are converted into this text structure. When loading, the program reads the file and reconstructs the character's information. I am extremely proud of this. Extremely. EXTREMELY.

...The `.chan` extension is custom to this project. It isn't an established file format, just a customised text file. But it's pretty convincing, right?!

## Limitations in v2.0

This is still an early version of the project. It's ~~fucking shit~~ got a few issues, mostly regarding user errors and file handling.

Here's what I'm currently aware of:

- Character names are used as filenames, meaning duplicate names can overwrite existing character files.
- Character names containing characters that aren't permitted in filenames may cause problems.
- Manually modifying `.chan` files into an invalid format may prevent them from loading correctly.
- The program currently has basic error handling for some incorrectly formatted or inaccessible files, but its validation could be improved.
- Traits are stored as individual lines. The current format does not support multi-line entries within a single trait.
- `.chan` files are stored in the directory from which the program is run.
- Age input still needs more robust validation to prevent non-numeric input from causing problems.

Future improvements will hopefully address these various issues.

## Things I discovered

Pathlib and glob. I am the globglobglankalab the shabadabadobadibalagaslag.

They are interesting though, so I'll have to do some extra learning on them before I add them in any other projects. It's here because I asked Google very kindly what I could do, so it suggested me these.

I also learned a little about reading and writing custom file formats, parsing text, and working with dictionaries and lists. Which is pretty cool, actually! :P

## Here's some photos!

<img width="522" height="332" alt="image" src="https://github.com/user-attachments/assets/8aef2b50-fdf8-4ce7-90e7-e7fae8e59c42" />

What you see when you first open the program, assuming you have no files. If you do, it's got a notice at the top with how many files exist.

<img width="348" height="386" alt="image" src="https://github.com/user-attachments/assets/130d0c4f-eb68-4d80-a780-12809126e58f" />

Updated editing of character qualities, and a better compact viewing-er. The compact-ness is better for having multiple characters, but want more than just their names.

<img width="400" height="316" alt="image" src="https://github.com/user-attachments/assets/64dcee7f-cd3c-49b0-a3ab-fe06962a86cb" />

Better editing! Can now edit each trait, and shows the newly changed character file.

<img width="291" height="233" alt="image" src="https://github.com/user-attachments/assets/25836c7b-c273-4abd-890a-8cddfd2ad667" />

Total file counter changes. Also, the change from y/n to 'yes i do' hopefully makes it less error-happening-able.

<img width="557" height="473" alt="image" src="https://github.com/user-attachments/assets/6f4bc3d4-8ee8-4e90-b7f1-6055fb264f06" />

Better info section, haha.


