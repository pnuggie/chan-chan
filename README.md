# Chan-chan: to save people to their own special `.chan` file <3 (v2.2)!

Reused parts from my older [python file system simulator](https://github.com/pnuggie/python-file-system-simulator) to make this.

It's very much still in development. However, I've made some improvements to the way character information is stored, moving away from the original pipe-separated format. Oh, and traits are better. Pics at the bottom!

## About ^_^

Chan-chan is a small Python command-line program that lets you create, view, search, edit and delete character files using a custom `.chan` file extension.

It started as a joke after accidentally typing `.chan` instead of `-chan`. I am a loser, you see. But I would *never* stoop to those losercore playlist levels of loserism. Nonetheless, please enjoy!

**Warning**: swearing. Haha.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

| Version | Changes |  
|---|---|
| **v1.0** | Original character file simulator using pipe-separated storage. |
| **v2.0** | Introduced a custom `.chan` text format, individual trait lists, a reader/writer, improved editing, and a compact character overview. |
| v2.1 | Added a new easter egg! This one's special cause it was harder to do. Scroll down to the *Easter eggs...* section for hints. |
| v2.2 | Separated `.chan` parsing and writing functionality into a reusable module, introducing `ccparsing()` and `ccwriting()`. Also fixed previous file-saving issues. |

## What's new? It's CHANYO!

- Separated `.chan` parsing and writing functionality into a reusable module.
- Introduced ***Chan-chan: Your Own!***
- Improved the organisation and modularity of the codebase.
- Fixed previous file-saving issues.

Visit [CHANYO.md](https://github.com/pnuggie/chan-chan/blob/main/CHANYO.md) for more info.

> Basically, Chan-chan handles character management, while CHANYO handles the conversion between Python data and the `.chan` text format.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Features!

- Create individual `.chan` character files!
- View saved characters in a compact overview, including their age and number of traits.
- Search for characters by name (case-iNsEnSiTiVe!).
- Edit character names, ages, and individual traits.
- Add multiple traits to a character, in bullet points!
- Delete character files (with more than just y/n, makes it more deliberate and hopefully less error-prone).
- Automatically load existing `.chan` files when the program starts.
- Store character information using a custom, human-readable file format.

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

The program uses the functions provided by Chan-chan: Your Own! to read and write this format. When saving, Python dictionaries and lists are converted into this text structure. When loading, the program reads the file and reconstructs the character's information. ***I am extremely proud of this. Extremely. EXTREMELY.***

...The `.chan` extension is custom to this project. It isn't an established file format, just a customised text file. But it's pretty convincing, right?!

## Limitations in v2.2

This is still an early version of the project. It's ~~fucking shit~~ got a few issues, mostly regarding user errors and file handling.

Here's what I'm currently aware of:

- Character names are used to determine filenames when writing. That's **bad**, because duplicate filenames can overwrite existing file names.
    - However, the `name.chan` thing is integral to the entire purpose of this program, so I really need to figure out an ID system...
- Character names containing characters that aren't permitted in filenames may cause problems.
- Manually modifying `.chan` files into an invalid format may prevent them from loading correctly.
- The program currently has basic error handling for some incorrectly formatted or inaccessible files, but its validation could be improved.
- Traits are stored as individual lines. The current format does not support multi-line entries within a single trait.
- `.chan` files are stored in the directory from which the program is run.
- Age input has basic validation, but could be improved to handle invalid or unexpected values more consistently.

Future improvements will hopefully address these various issues.

## Things I discovered

Pathlib and glob. I am the globglobglankalab the shabadabadobadibalagaslag.

They are interesting though, so I'll have to do some extra learning on them before I add them in any other projects. It's here because I asked Google very kindly what I could do, so it suggested me these.

I also learned a little about reading and writing custom file formats, parsing text, and working with dictionaries and lists. Which is pretty cool, actually! :P

## Easter eggs...

1. Type `i love you` in the main menu (instead of 1-7)
  - It'll give off real DDLC vibes! Or Chan-chan will look dumb. Either way, it's a cool response.

2. Name a character `chan-chan`.
  - Returns a special output...
    - Same with renaming.

3. Search for `chan-chan`.
  - Reveals a secret file! However this is just for show and isn't actually saved.

<details>
  <summary>
    
  ### Spoiler outputs!
  
  </summary>
  
### 1. Output:

```
awh. that's...
...so sweet.
but ive taken something from you.
would you like to see? (yes/no):
```
If you enter yes:

```
cute os username, [your OS username].
sleep tight, my love. Chan-chan will never forget you.
```
If you enter anything else:

```
hah, it wasn't a real choice anyway.
cute os username, [your OS username].
sleep tight, my love. Chan-chan will never forget you.
```

### 2. Output: 
- `Chan-chan is honoured! But you should try someone else :)`
  - Same for renaming.
### 3. Output:
  
```
--- secret file opened! ---
name: Chan-chan!
age: forever <3 (born 2026)
traits: super kawaii!
```
</details>

## Here's some photos!

<img width="522" height="332" alt="image" src="https://github.com/user-attachments/assets/8aef2b50-fdf8-4ce7-90e7-e7fae8e59c42" />

What you see when you first open the program, assuming you have no files. If you do, it's got a notice at the top with how many files exist.

<img width="348" height="386" alt="image" src="https://github.com/user-attachments/assets/130d0c4f-eb68-4d80-a780-12809126e58f" />

Updated character editing and a more compact overview, showing character ages and trait counts alongside their names.

<img width="400" height="316" alt="image" src="https://github.com/user-attachments/assets/64dcee7f-cd3c-49b0-a3ab-fe06962a86cb" />

Better editing! Can now edit each trait, and shows the newly changed character file.

<img width="291" height="233" alt="image" src="https://github.com/user-attachments/assets/25836c7b-c273-4abd-890a-8cddfd2ad667" />

Total file counter changes. Also, the change from y/n to 'yes i do' hopefully makes it less error-happening-able.

<img width="557" height="473" alt="image" src="https://github.com/user-attachments/assets/6f4bc3d4-8ee8-4e90-b7f1-6055fb264f06" />

Better info section, haha.


