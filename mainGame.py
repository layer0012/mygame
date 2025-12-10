from gameBackground import gameCharacter, warlockClass

charName = input('Name your character: ')
classChoice = input('Select class\n1) fighter\n2) warlock\n: ')

if classChoice.lower() in ["1", "fighter"]:
    userCharacter = gameCharacter(charName)
elif classChoice.lower() in ["2", "warlock"]:
    userCharacter = warlockClass(charName)
else:
    print("Invalid choice! Defaulting to fighter.")
    userCharacter = gameCharacter(charName)

print(f'\n{userCharacter}')
