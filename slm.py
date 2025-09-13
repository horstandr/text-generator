import ast
import random

# MENU
print('''
    S L M
    Small Language Model
    Which language?
    EN - FR - NL
''')
lang = input()
lang = lang.lower()

if lang=="en":
    keyword = input('Please input a word to generate a text: ')
    length = input('Please input the desired length of your text: ')
elif lang=="fr":
    keyword = input("S'il vous plaît, entrez un mot pour generer un texte: ")
    length = input("S'il vous plaît, entrez la longeur désirée du texte: ")
elif lang=="nl":
    keyword = input("Voer alstublieft een woord in om een tekst te genereren: ")
    length = input("Voer alstublieft de gewenste lengte van de tekst in: ")
else:
    print('This language is not supported yet.')
    print("Cette langue n'est pas encore supporté.")
    print("Deze taal wordt nog niet ondersteund.")

# Make the inputs usable.
length = int(length)
keyword = keyword.lower()

# Load the database.
input = open('text-generator/json.txt', 'r')
data = input.readline()
input.close()

dictionary = ast.literal_eval(data)

if keyword not in dictionary:
    if lang=="en":
        print("This word was not founnd. Error 404")
    elif lang=="fr":
        print("Ce mot n'est pas trouvé. Erreure 404")
    elif lang=="nl":
        print('Dit woord is niet gevonden. Foutcode 404')
    
    quit()

output = keyword
new_word = random.choice(dictionary[keyword])
for i in range(length):
    output += " " + new_word
    new_word = random.choice(dictionary[new_word])

if lang=="en":
    print(f"Generated text ({length} words long):")
elif lang=="fr":
    print(f"Voici votre texte du {length} mots:")
elif lang=="nl":
    print(f"Hier is uw tekst met een lengte van {length} woorden:")

print(output)