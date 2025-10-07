import random
Name =  str(input("Enter your name player 1: "))


player = {
        "name": Name,
        "health": 100,
        "attack": 10,
        "defense": 5,
        "X": 0,
        "Y": 0
 }
Trishula = {
        "name": "Trishula",
        "health": 80,
        "attack": 50,
        "defense": 3,
        "X": random.randint(-5, 5),
        "Y": random.randint(-5, 5)
 }

LavaGolem = {
    "name": "Lava Golem",
    "health": 120,
    "attack": 20,
    "defense": 8,
    "X": random.randint(-5, 5),
    "Y": random.randint(-5, 5)
 }

potion = {
    "name": "Health Potion",
    "heal_amount": 20
}

diamondArmor = {
    "name": "Diamond Armor",
    "defense_boost": 30
}


# Game loop
turn = 0
print("Welcome to the adventure game!")
while player["health"] > 0:
    print("actually your information is : ", player)
   
    direction = input("Enter direction (up, down, left, right): ").lower()
    randomizer = random.randint(1,5)
    
    if direction == "up":
        player["Y"] += 1
        if randomizer == 1 :

            # Encounter with Trishula
            print("You found Trishula!")
            player["X"] = Trishula["X"]
            player["Y"] = Trishula["Y"]
            a= int(input("Choose your attack power beetween 1 to 10: "))
            luck = random.randint(1, 10)
            if a == luck :
                Trishula["health"] -= player["attack"]
                print(f"You hit Trishula! Trishula's health is now {Trishula['health']}.")
            else:
                if player["defense"] > 0:
                    player["defense"] -= Trishula["attack"]
                    print("your have no more defense your defense is now ")
                else:
                    print("You missed!")
                    player["health"] -= Trishula["attack"]
                    print("your life is now ", player["health"])
                    turn += 1
        elif randomizer == 2 :
            #lava golem encounter
            print("You found Lava Golem!")
            player["X"] = LavaGolem["X"]
            player["Y"] = LavaGolem["Y"]
            a= int(input("Choose your attack power beetween 1 to 10: "))
            luck = random.randint(1, 10)
            if a == luck :
                LavaGolem["health"] -= player["attack"]
                print(f"You hit Lava Golem! Lava Golem's health is now {LavaGolem['health']}.")
            else:
                print("You missed!")
                player["health"] -= LavaGolem["attack"]
                print("your life is now ", player["health"])
                turn += 1

        elif randomizer == 3 :
            # Health Potion encounter
            print("You found a Health Potion!")
            player["health"] += potion["heal_amount"]
            if player["health"] > 100:
                player["health"] = 100
            print(f"You used the Health Potion. Your health is now {player['health']}.")
            turn += 1

        elif randomizer == 4 :
            # Diamond Armor encounter
            print("You found Diamond Armor!")
            player["defense"] += diamondArmor["defense_boost"]
            print(f"You equipped the Diamond Armor. Your defense is now {player['defense']}.")
            turn += 1
        else:
            print("No enemies found.")
            print(f"New position: ({player['X']}, {player['Y']})")
            turn += 1


            
    elif direction == "down":
        player["Y"] -= 1

        #trishula encounter
        if randomizer == 1 :
            print("You found Trishula!")
            player["X"] = Trishula["X"]
            player["Y"] = Trishula["Y"]
            a= int(input("Choose your attack power beetween 1 to 10: "))
            luck = random.randint(1, 10)
            if a == luck :
                Trishula["health"] -= player["attack"]
                print(f"You hit Trishula! Trishula's health is now {Trishula['health']}.")
                turn += 1
            else:
                print("You missed!")
                player["health"] -= Trishula["attack"]
                print("your life is now ", player["health"])
                turn += 1

        # Encounter with Lava Golem
        elif randomizer == 2 :
            print("You found Lava Golem!")
            player["X"] = LavaGolem["X"]
            player["Y"] = LavaGolem["Y"]
            a= int(input("Choose your attack power beetween 1 to 10: "))
            luck = random.randint(1, 10)
            if a == luck :
                LavaGolem["health"] -= player["attack"]
                print(f"You hit Lava Golem! Lava Golem's health is now {LavaGolem['health']}.")
                turn += 1
            else:
                print("You missed!")
                player["health"] -= LavaGolem["attack"]
                print("your life is now ", player["health"])
                turn += 1
        elif randomizer == 3 :
            # Health Potion encounter
            print("You found a Health Potion!")
            player["health"] += potion["heal_amount"]
            if player["health"] > 100:
                player["health"] = 100
            print(f"You used the Health Potion. Your health is now {player['health']}.")
            turn += 1
        elif randomizer == 4 :
            # Diamond Armor encounter
            print("You found Diamond Armor!")
            player["defense"] += diamondArmor["defense_boost"]
            print(f"You equipped the Diamond Armor. Your defense is now {player['defense']}.")
            turn += 1
        else:
            print("No enemies found.")
            print(f"New position: ({player['X']}, {player['Y']})")
            turn += 1
        
    elif direction == "left":
        player["X"] -= 1
        #trishula encounter
        if randomizer == 1 :
            print("You found Trishula!")
            player["X"] = Trishula["X"]
            player["Y"] = Trishula["Y"]
            a= int(input("Choose your attack power beetween 1 to 10: "))
            luck = random.randint(1, 10)
            if a == luck :
                Trishula["health"] -= player["attack"]
                print(f"You hit Trishula! Trishula's health is now {Trishula['health']}.")
                turn += 1
            else:
                if player["defense"] > 0:
                    player["defense"] -= Trishula["attack"]
                    print("your have no more defense your defense is now ")
                else:
                    print("You missed!")
                    player["health"] -= Trishula["attack"]
                    print("your life is now ", player["health"])
                    turn += 1
                
        elif randomizer == 2 :
            #lava golem encounter
            print("You found Lava Golem!")
            player["X"] = LavaGolem["X"]
            player["Y"] = LavaGolem["Y"]
            a= int(input("Choose your attack power beetween 1 to 10: "))
            luck = random.randint(1, 10)
            if a == luck :
                LavaGolem["health"] -= player["attack"]
                print(f"You hit Lava Golem! Lava Golem's health is now {LavaGolem['health']}.")
                turn += 1
            else:
                print("You missed!")
                player["health"] -= LavaGolem["attack"]
                print("your life is now ", player["health"])
                turn += 1
        elif randomizer == 3 :
            # Health Potion encounter
            print("You found a Health Potion!")
            player["health"] += potion["heal_amount"]
            if player["health"] > 100:
                player["health"] = 100
            print(f"You used the Health Potion. Your health is now {player['health']}.")
            turn += 1

        elif randomizer == 4 :
            # Diamond Armor encounter
            print("You found Diamond Armor!")
            player["defense"] += diamondArmor["defense_boost"]
            print(f"You equipped the Diamond Armor. Your defense is now {player['defense']}.")
            turn += 1
        else:
            print("You missed!")
            player["health"] -= LavaGolem["attack"]
            print("your life is now ", player["health"])
            turn += 1
        print("No enemies found. your walking to left with bravore")
        print(f"New position: ({player['X']}, {player['Y']})")
        turn += 1
    
    
    elif direction == "right":
        player["X"] += 1
        #trishula encounter
        if randomizer == 1 :
            print("You found Trishula!")
            player["X"] = Trishula["X"]
            player["Y"] = Trishula["Y"]
            a= int(input("Choose your attack power beetween 1 to 10: "))
            luck = random.randint(1, 10)
            if a == luck :
                Trishula["health"] -= player["attack"]
                print(f"You hit Trishula! Trishula's health is now {Trishula['health']}.")
                turn += 1
            else:
                if player["defense"] > 0:
                    player["defense"] -= Trishula["attack"]
                    print("your have no more defense your defense is now ")
                else:
                    print("You missed!")
                    player["health"] -= Trishula["attack"]
                    print("your life is now ", player["health"])
                    turn += 1
        elif randomizer == 2 :
            #lava golem encounter
            print("You found Lava Golem!")
            player["X"] = LavaGolem["X"]
            player["Y"] = LavaGolem["Y"]
            a= int(input("Choose your attack power beetween 1 to 10: "))
            luck = random.randint(1, 10)
            if a == luck :
                LavaGolem["health"] -= player["attack"]
                print(f"You hit Lava Golem! Lava Golem's health is now {LavaGolem['health']}.")
                turn += 1
            else:
                if player["defense"] > 0:
                    player["defense"] -= Trishula["attack"]
                    print("your have no more defense your defense is now ")
                else:
                    print("You missed!")
                    player["health"] -= LavaGolem["attack"]
                    print("your life is now ", player["health"])
                    turn += 1
                print(f"New position: ({player['X']}, {player['Y']})")
        elif randomizer == 3 :
            # Health Potion encounter
            print("You found a Health Potion!")
            player["health"] += potion["heal_amount"]
            if player["health"] > 100:
                player["health"] = 100
            print(f"You used the Health Potion. Your health is now {player['health']}.")
            turn += 1

        elif randomizer == 4 :
            # Diamond Armor encounter
            print("You found Diamond Armor!")
            player["defense"] += diamondArmor["defense_boost"]
            print(f"You equipped the Diamond Armor. Your defense is now {player['defense']}.")
            turn += 1
        else:
            print("No enemies found.")
            print(f"New position: ({player['X']}, {player['Y']})")
            turn += 1
    else:
        print("Invalid direction!")
        print(f"New position: ({player['X']}, {player['Y']})")

print("Game Over! Your health has dropped to zero. your final position is ", player["X"], player["Y"])
print("Total turns taken: ", turn)