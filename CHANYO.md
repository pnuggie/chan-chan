# Chan-chan: Your Own!

## Do you already use Chan-chan on its own? Well, this isn't for you then.

This is the `import chanyo` stuff you'll see in the new version of Chan-chan.

I'm very proud of it. It's like my baby. I think.

> You don't need to use the main Chan-chan application to use CHANYO.

## So, what is it?

Chan-chan: Your Own! is a Python module designed to let *nerds* work with the `.chan` file format independently of the main Chan-chan application.

You don't need Chan-chan itself to use it. If you want to incorporate `.chan` files into your own Python projects, this is where you'd start.

The main application handles character management, while CHANYO handles the conversion between Python data and the `.chan` text format.

---

## Getting started

You don't need to install anything fancy! Wahay! Yay! Yay! Yay! Rejoice! Rejoice! Fist my bump! Amaze amaze amaze! Happy birthday?

**Requirements:**
- Python 3
- No external Python packages required.

**To get started:**

1. Download `chanyo.py` from this repository.
2. Place it in your Python project's directory.
3. Import it:

```python
import chanyo
```

...Yeah. Um. That- That's it.

Have fun, *nerd*.

---

## Working with character data

CHANYO uses Python dictionaries to represent character information. Yes that's the official abbreviation. I considered CHAN:YO! but that didn't work with the file name, so... 

Stupid symbols...

Anyway, the current expected structure looks like this:

```python
character = {
    "name": "smiley man",
    "age": 69,
    "traits": ["happy!", "smiley", "we dont talk about alton towers."]
}
```

| Key | Expected data type | Example |
|---|---|---|
| `name` | String | `"smiley man"` |
| `age` | Integer | `69` |
| `traits` | List of strings | `["happy!", "smiley", "we dont talk about alton towers."]` |

The dictionary should contain all three keys (`name`, `age` and `traits`) with the expected data types shown above.

These dictionaries can then be used with the functions below.

## Available functions

### `ccwriting(character)`

Writes character data into a `.chan` file.

**Parameter:**
- `character` — a dictionary containing the character's name, age and traits.

**Example:**

```python
import chanyo

character = {
    "name": "smiley man",
    "age": 69,
    "traits": ["happy!", "smiley", "we dont talk about alton towers."]
}

chanyo.ccwriting(character)
```

This creates a file named `smiley man.chan` in the current working directory. **Note: If a file with the same name already exists, it will be overwritten.**

The function writes the character information into the custom `.chan` text format.

**Return value:** None.

### `ccparsing(lines)`

Parses a list of `.chan` file lines into a Python dictionary.

**Parameter:**
- `lines` — a list of strings, usually obtained using `file.readlines()`.

**Example:**

```python
import chanyo

with open("smiley man.chan", "r") as file:
    lines = file.readlines()

character = chanyo.ccparsing(lines)

print(character)
```

**Expected output:**

```python
{
    "name": "smiley man",
    "age": 69,
    "traits": ["happy!", "smiley", "we dont talk about alton towers."]
}
```

**Return value:** A dictionary containing the parsed character information.

**Possible errors:**
- `ValueError` — raised if the character name is missing or the age cannot be converted into an integer.
- Other malformed or incomplete `.chan` files may also cause problems, as validation is currently limited.

Chan-chan is still in development anyway, so, errors are *bound* to exist. Sorry :(

## The `.chan` file format

Each character is stored in an individual `.chan` file.

The format is plain text and currently follows this general structure:

```text
default's character file!!

========

Name: default

Age: 90

Traits:
- wait what why am i in a code block
- get me out please
- my name isn't default its
```

The module reads and writes this structure, converting between the text format and the Python dictionaries.

The `.chan` extension is custom to this project. It isn't an established file format, just a customised text file. Pretty convincing, though, aint it?!

---

## Limitations

CHANYO is still developing, so there are a few things worth keeping in mind:

- The current parser expects the custom `.chan` structure described above.
- Character names are used to determine filenames when writing. That's **bad**. Although integral to the entire purpose of this program, I need to figure out an ID system.
- Traits are stored as individual lines, so multi-line traits aren't currently supported.
- Character names containing characters that aren't permitted in filenames may cause errors when writing files.
- The parser expects age values to be convertible into integers.
- The current functions don't provide extensive validation of character dictionaries.

Future improvements may address some of these limitations.

## Future plans

I plan to add `ccread()` / `ccreading()` just for convenience. I don't know when.

The intention is to make opening and parsing a `.chan` file possible through one function, rather than having to open the file and pass its lines into `ccparsing()` separately.

Deal with it.

---

## A note

Chan-chan: Your Own! is still developing. Its functionality and documentation may change as the main Chan-chan project evolves. There's also a chance the entire thing ~~fucks off into oblivion~~ is formally decommissioned without prior notice.
