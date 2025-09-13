# Text Generator
This text generator is an extremely basic language model (SLM).

## Table of contents
- [Dependecies]()
- [Usage](#usage)

## Dependencies
Paste the following code into the terminal:
```
pip3 install random
pip3 install ast
pip3 install re
```

## Usage
You can input a text into the `input.txt` file to be used in model training. When you give the program the book _Frankenstein_ for example, it will generate a piece of text that looks like it came straight out of _Frankenstein_. When you give it a Terms of Service agreement, it will spit out legal terms.
1. Input a large blob of text into `input.txt`. The more text you have, the better the text will be. Some cool ideas for text include:
    * A famous book
    * Legal text
    * Lorem ipsum
2. Run `text-to-slm.py`. This will:
    1. Clean up your text.
    2. Remove punctuation, capital letters and other characters.
    3. Convert the cleaned text into a relations dictionary.
3. Run `slm.py`. This program will generate the text.
