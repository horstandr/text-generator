import re

# STEP 1: Convert .txt file to a string, and debloat the text.

# Open the file and read the text line by line as an array.
input = open("input.txt", 'r')
print('Opening file...')
lines = input.readlines()
print('Lines read.')
input.close()

# Remove all the \n's and join the lines together in a string.
text = " ".join(str(x)[0:-1] for x in lines)

# Filter the text: remove keywords.
text=text.lower()
text=text.replace('.','')
text=text.replace(',','')
text=text.replace('!','')
text=text.replace('?','')
text=text.replace('- ','')
text=text.replace('*','')
text=text.replace(';','')
text=text.replace(':','')
text=text.replace('"','')
text=text.replace("'",'')
text=text.replace("_",'')
text=text.replace("+",'')
text=text.replace("=",'')
text=text.replace("#",'')
text=text.replace("$",'')
text=text.replace("%",'')
text=text.replace("^",'')
text=text.replace("&",'')
text=text.replace("~",'')
text=text.replace("”",'')
cleaned = re.sub(r"\([^)]*\)", "", text).strip()
cleaned = re.sub(r"\[[^)]*\]", "", cleaned).strip()
# Text is cleaned.
print('Text is cleaned up.')

# STEP 2: Convert the string to an array and get the relations between a word.

# Converts string to array.
text_arr = cleaned.split(' ')

# Creates dictionary with all the words that follow one word.
dictionary = {}
for i in range(len(text_arr)):
    if i!=len(text_arr)-1:
        if text_arr[i] != "" and text_arr[i+1] != "":
            if text_arr[i] in dictionary:
                dictionary[text_arr[i]].append(text_arr[i+1])
            else:
                dictionary[text_arr[i]] = [text_arr[i+1]]
print('Dictionary is made.')

# Writes the dictionary to output.txt
output = open('json.txt', 'w')
output.write(str(dictionary))
output.close()

print('[ℹ] Data saved to json.txt')