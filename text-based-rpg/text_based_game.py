#First Section
#Create a character. Player should be able to choose Name, description, sex, and race.
name = input("Please type your name: ")
description = input("Please type a brief description: ")
while True:
    sex = input("Please type your sex (Male or Female): ")
    if sex == "Male":
        print("You chose Male!")
        break
    elif sex == "Female":
        print("You chose Female!")
        break
    print("Try again")
while True:
    race = input("Please type your race (Human, Elf, or Orc): ")
    if race == "Human":
        print("You chose Human!")
        break
    elif race == "Elf":
        print("You chose Elf!")
        break
    elif race == "Orc":
        print("You chose Orc!")
        break
    print("Try again")
print("XXXXXXXXXXXXXXXXXX")
print("XXXOOXXXOOXXXOOXXX")
print(f"Welcome to the realm {name}!\nSome information about you: {description}")
print(f"You chose the {sex} {race}.\nIt's time for your journey to begin!")
print("XXXOOXXXOOXXXOOXXX")
print("XXXXXXXXXXXXXXXXXX")
input("Press enter to continue! ")
print("-------------------------------------------------------------")

# Character stats. Create a dictionary. Strength, Dexterity, charisma, and gold. 

char1 = (f"Character build for {sex} {race}")
print(char1.upper())

import random

rn1 = random.randrange(1,10)
rn2 = random.randrange(1,10)
rn3 = random.randrange(1,10)
gold1 = random.randrange(15,20)

human_build = {
    "Strength": rn1,
    "Dexterity": rn2,
    "Charisma": rn3,
    "Gold": gold1
}

elf_build = {
    "Strength": rn1,
    "Dexterity": rn2,
    "Charisma": rn3,
    "Gold": gold1
}

orc_build = {
    "Strength": rn1,
    "Dexterity": rn2,
    "Charisma": rn3,
    "Gold": gold1
}

if race == "Human":
    print(f"{human_build}")
elif race == "Elf":
    print(f"{elf_build}")
elif race == "Orc":
    print(f"{orc_build}")
else:
    print("Nothing selected")

# Set of other stats that track health, magic, and armor. They will be random 

char2 = (f"Character stats for {sex} {race}")
print(char2.upper())

import random

rn4 = random.randrange(20,30)
rn5 = random.randrange(10,20)
rn6 = random.randrange(10,20)

human_stats = {
    "Health": rn4,
    "Magic": rn5,
    "Armor": rn6
}

elf_stats = {
    "Health": rn4,
    "Magic": rn5,
    "Armor": rn6
}

orc_stats = {
    "Health": rn4,
    "Magic": rn5,
    "Armor": rn6
}

if race == "Human":
    print(f"{human_stats}")
elif race == "Elf":
    print(f"{elf_stats}")
elif race == "Orc":
    print(f"{orc_stats}")
else:
    print("Nothing selected")
input("Press enter to continue! ")
print("-------------------------------------------------------------")

#Second Section
#Define a Trader. Players will spend gold for items. Use a dictionary. Trader items will be keys paired with prices that are values.
print("----HELLO STRANGER!----")
print("----What are ya buyin?----")

text1 = "GOLD AMOUNT:"

if race == "Human":
    print(text1, human_build["Gold"])
elif race == "Elf":
    print(text1, elf_build["Gold"])
elif race == "Orc":
    print(text1, orc_build["Gold"])
else:
    print("Didn't work")

# Items you can purchase
purchase_items = {
    "Sword": 8,
    "Axe": 10,
    "Mace": 9,
}

# Players Inventory
inventory = {}

# Equipped item
equipped_weapon = {}

 # Initial display of items for player to purchase on screen
print(purchase_items)

# Begin the purchasing of a item from the trader.
text2 = "Remaining Gold:"

# If you select a Human...
if race == "Human":
    # Interation while True
    while True:
        key1 = input("What's the first weapon you want to buy? ") # Input Sword, Axe, or Mace. Case sensitive.
        if key1 in purchase_items: # Once selected remove gold and add first item to Inventory
            remaining1 = human_build["Gold"] - purchase_items[key1]
            inventory[key1] = purchase_items.pop(key1)
            inventory[key1] = random.randrange(2,6)
            print(text2, remaining1)
            print(f"You purchased a(n) {key1}!")
            print(purchase_items)

            while True:
                prompt1 = input("Would you like to buy another weapon (Yes or No)? ") # Enter Yes or No. Case Sensitive.
                if prompt1 == "Yes":
                    key2 = input("What's the second weapon you want to buy? ") # If amount is less than 0 or equal to 0. Insufficient funds!
                    if key2 in purchase_items: # Once selected remove gold and add second item to inventory
                        remaining2 = remaining1 - purchase_items[key2]
                        if remaining2 >= 0: # Greater than 0 will trigger iteration to continue.
                            inventory[key2] = purchase_items.pop(key2)
                            inventory[key2] = random.randrange(2,6)
                            print(text2, remaining2)
                            print(f"You purchased a(n) {key2}!")
                            print(purchase_items)
                            break
                        else:
                            print("Insufficient funds! Starting over")
                    else:
                        print("Try again!")
                elif prompt1 == "No":
                    print("Have a lovely day!")
                    break
                else:
                    ("Try again!")
            if prompt1 == "No" or prompt1 == "Yes":
                break
        else:
            print("Try again!")
# If you select Elf...
elif race == "Elf":
    # Interation while True
    while True:
        key1 = input("What's the first weapon you want to buy? ") # Input Sword, Axe, or Mace. Case sensitive.
        if key1 in purchase_items: # Once selected remove gold and add first item to Inventory
            remaining1 = elf_build["Gold"] - purchase_items[key1]
            inventory[key1] = purchase_items.pop(key1)
            inventory[key1] = random.randrange(2,6)
            print(text2, remaining1)
            print(f"You purchased a(n) {key1}!")
            print(purchase_items)

            while True:
                prompt1 = input("Would you like to buy another weapon (Yes or No)? ") # Enter Yes or No. Case Sensitive.
                if prompt1 == "Yes":
                    key2 = input("What's the second weapon you want to buy? ") # If amount is less than 0 or equal to 0. Insufficient funds!
                    if key2 in purchase_items: # Once selected remove gold and add second item to inventory
                        remaining2 = remaining1 - purchase_items[key2]
                        if remaining2 >= 0: # Greater than 0 will trigger iteration to continue.
                            inventory[key2] = purchase_items.pop(key2)
                            inventory[key2] = random.randrange(2,6)
                            print(text2, remaining2)
                            print(f"You purchased a(n) {key2}!")
                            print(purchase_items)
                            break
                        else:
                            print("Insufficient funds! Starting over")
                    else:
                        print("Try again!")
                elif prompt1 == "No":
                    print("Have a lovely day!")
                    break
                else:
                    ("Try again")
            if prompt1 == "No" or prompt1 == "Yes":
                break
        else:
            print("Try again!")
# If you select Orc...
elif race == "Orc":
    # Interation while True
    while True:
        key1 = input("What's the first weapon you want to buy? ") # Input Sword, Axe, or Mace. Case sensitive.
        if key1 in purchase_items: # Once selected remove gold and add first item to Inventory
            remaining1 = human_build["Gold"] - purchase_items[key1]
            inventory[key1] = purchase_items.pop(key1)
            inventory[key1] = random.randrange(2,6)
            print(text2, remaining1)
            print(f"You purchased a(n) {key1}!")
            print(purchase_items)

            while True:
                prompt1 = input("Would you like to buy another weapon (Yes or No)? ") # Enter Yes or No. Case Sensitive.
                if prompt1 == "Yes":
                    key2 = input("What's the second weapon you want to buy? ") # If amount is less than 0 or equal to 0. Insufficient funds!
                    if key2 in purchase_items: # Once selected remove gold and add second item to inventory
                        remaining2 = remaining1 - purchase_items[key2]
                        if remaining2 >= 0: # Greater than 0 will trigger iteration to continue.
                            inventory[key2] = purchase_items.pop(key2)
                            inventory[key2] = random.randrange(2,6)
                            print(text2, remaining2)
                            print(f"You purchased a(n) {key2}!")
                            print(purchase_items)
                            break 
                        else:
                            print("Insufficient funds! Starting over")
                    else:
                        print("Try again!")
                elif prompt1 == "No":
                    print("Have a lovely day!")
                    break
                else:
                    ("Try again")
            if prompt1 == "No" or prompt1 == "Yes":
                break
        else:
            print("Try again")

# Show what items are in the Inventory dictionary. 
for keys, values in inventory.items():
    print("-------------------------------------------------------------")
    print(f"Now in your inventory {inventory}")
    print("-------------------------------------------------------------")
    break

#Third Section
# Combat system that allows characters to select weapon for combat.
input("Your about to enter Combat. Press ENTER to continue: ")
print("-------------------------------------------------------------")
print("-------------------------------------------------------------")
print("-------------------------------------------------------------")
print("Items in your inventory:",inventory)

# Select Weapon from the inventory and add it as an equipped weapon.
weapon_list = list(inventory.keys())

while True:
    select_weapon = input("Select weapon from inventory: ")
    if select_weapon in weapon_list:
        equipped_weapon[select_weapon] = inventory.pop(select_weapon)
        print("Currently equipped:", equipped_weapon)
        break
    else:
        ("Try again")

# Who is your opponent?

import random

# Random stats
rn7 = random.randrange(1,10)
rn8 = random.randrange(1,10)
rn9 = random.randrange(1,10)
rn10 = random.randrange(20,30)
rn11 = random.randrange(10,20)
rn12 = random.randrange(10,20)
rn13 = random.randrange(2,6)
rn14 = random.randrange(2,6)

# Players you can face off against. 
players = ["Battle Mage", "Knight"]

opponent_build = {
    "Strength": rn7,
    "Dexterity": rn8,
    "Charisma": rn9,
}

opponent_stats = {
    "Health": rn10,
    "Magic": rn11,
    "Armor": rn12
}

opponent_equipped_weapons = {
    "Sword": rn13,
    "Lance": rn14
}

opponent = input("Choose your opponent (Battle Mage or Knight): ")
if opponent == players[0]:
    weapon1 = opponent_equipped_weapons["Sword"]
    print("You will fight", players[0])
    print("They have chosen a Sword(Damage):",weapon1)
    print(players[0], opponent_build)
    print(players[0], opponent_stats)
elif opponent == players[1]:
    weapon2 = opponent_equipped_weapons["Lance"]
    print("You will fight", players[1])
    print("They have chosen a Lance(Damage):",weapon2)
    print(players[1], opponent_build)
    print(players[1], opponent_stats)
else:
    print("Try again")

#Attack each other.

actions = ["Attack"]

print("-------------------------------------------------------------")
print("-------------------------------------------------------------")
input("Attack your opponent! Press Enter!:")

# Use eqw_values variable to help with calulations. It converts equipped weapons dictionary into a list then accesses the integer in the list. 
list_result = list(equipped_weapon.values())
eqw_values = list_result[0]

# If you select Human...
if race == "Human":
    while human_stats["Health"] > 0 and opponent_stats["Health"] > 0: # Need to do combat until someone dies.
        damage1 = input("Type (Attack):")
        if damage1 == actions[0] and random.randrange(1,10) < human_build["Dexterity"]:
            opponent_stats["Health"] -= eqw_values # Weapon damage calulations
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
            print("***HIT OPPONENT!***")
            print("OPPONENT HEALTH:", opponent_stats["Health"])
            print("ATTACK DAMAGE:", eqw_values) # Amount of damage dealt to be displayed.
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
        else:
            print("---YOU MISSED!---")
        if opponent == players[0] and random.randrange(1,10) < opponent_build["Dexterity"]:
            human_stats["Health"] -= weapon1 # Weapon damage calulations
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
            print("***OPPONENT ATTACKED YOU!***")
            print("YOUR HEALTH:", human_stats["Health"])
            print("ATTACK DAMAGE:", weapon1) # Amount of damage dealt to be displayed.
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
        elif opponent == players[1] and random.randrange(1,10) < opponent_build["Dexterity"]:
            human_stats["Health"] -= weapon2 # Weapon damage calulations
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
            print("***OPPONENT ATTACKED YOU!***")
            print("YOUR HEALTH:", human_stats["Health"])
            print("ATTACK DAMAGE:", weapon2) # Amount of damage dealt to be displayed.
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
        else:
            print("---OPPONENT MISSED---")
    if human_stats["Health"] <= 0:
        print("YOU LOST!!")
    else:
        print("YOU DEFEATED YOUR OPPONENT! CONGRATULATIONS!")
# If you select Elf...
elif race == "Elf":
    while elf_stats["Health"] > 0 and opponent_stats["Health"] > 0: # Need to do combat until someone dies.
        damage1 = input("Type (Attack):")
        if damage1 == actions[0] and random.randrange(1,10) < elf_build["Dexterity"]:
            opponent_stats["Health"] -= eqw_values # Weapon damage calulations...... These is a keyword error if I buy two weapons. 
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
            print("***HIT OPPONENT!***")
            print("OPPONENT HEALTH:", opponent_stats["Health"])
            print("ATTACK DAMAGE:", eqw_values) # Amount of damage dealt to be displayed.
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
        else:
            print("---YOU MISSED!---")
        if opponent == players[0] and random.randrange(1,10) < opponent_build["Dexterity"]:
            elf_stats["Health"] -= weapon1 # Weapon damage calulations
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
            print("***OPPONENT ATTACKED YOU!***")
            print("YOUR HEALTH:", elf_stats["Health"])
            print("ATTACK DAMAGE:", weapon1) # Amount of damage dealt to be displayed.
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
        elif opponent == players[1] and random.randrange(1,10) < opponent_build["Dexterity"]:
            elf_stats["Health"] -= weapon2 # Weapon damage calulations
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
            print("***OPPONENT ATTACKED YOU!***")
            print("YOUR HEALTH:", elf_stats["Health"])
            print("ATTACK DAMAGE:", weapon2) # Amount of damage dealt to be displayed.
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
        else:
            print("---OPPONENT MISSED---")
    if elf_stats["Health"] <= 0:
        print("YOU LOST!!")
    else:
        print("YOU DEFEATED YOUR OPPONENT! CONGRATULATIONS!")
# If you select Orc...
elif race == "Orc":
    while orc_stats["Health"] > 0 and opponent_stats["Health"] > 0: # Need to do combat until someone dies.
        damage1 = input("Type (Attack):")
        if damage1 == actions[0] and random.randrange(1,10) < orc_build["Dexterity"]:
            opponent_stats["Health"] -= eqw_values # Weapon damage calulations
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
            print("***HIT OPPONENT!***")
            print("OPPONENT HEALTH:", opponent_stats["Health"])
            print("ATTACK DAMAGE:", eqw_values) # Amount of damage dealt to be displayed.
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
        else:
            print("---YOU MISSED!---")
        if opponent == players[0] and random.randrange(1,10) < opponent_build["Dexterity"]:
            orc_stats["Health"] -= weapon1 # Weapon damage calulations
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
            print("***OPPONENT ATTACKED YOU!***")
            print("YOUR HEALTH:", orc_stats["Health"])
            print("ATTACK DAMAGE:", weapon1) # Amount of damage dealt to be displayed.
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
        elif opponent == players[1] and random.randrange(1,10) < opponent_build["Dexterity"]:
            orc_stats["Health"] -= weapon2 # Weapon damage calulations
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
            print("***OPPONENT ATTACKED YOU!***")
            print("YOUR HEALTH:", orc_stats["Health"])
            print("ATTACK DAMAGE:", weapon2) # Amount of damage dealt to be displayed.
            print("-------------------------------------------------------------")
            print("-------------------------------------------------------------")
        else:
            print("---OPPONENT MISSED---")
    if orc_stats["Health"] <= 0:
        print("YOU LOST!!")
    else:
        print("YOU DEFEATED YOUR OPPONENT! CONGRATULATIONS!")