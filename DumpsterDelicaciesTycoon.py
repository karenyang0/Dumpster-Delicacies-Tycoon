import random
import sys

class CustomerCreator:
    def __init__(self, name, freshness, size, pick):
        self.name = name
        self.freshness = freshness
        self.size = size
        self.pick = pick

    def preference(self):
        if self.pick == 0:
            print(f"Customer: 'Hi! I'm looking for something to eat.\nI'm craving a {self.name}.'\n")
        elif self.pick == 1:
            print(f"Customer: 'Hi! I'm looking for something to eat.\nServe me a {self.freshness} delicacy.'\n")
        elif self.pick == 2:
            print(f"Customer: 'Hi! I'm looking for something to eat.\nWhat about a {self.size} delicacy?'\n")

    def check(self, food):
        if self.pick == 0:
            if self.name == food.name:
                input("\nCustomer: 'Just what I wanted! Thank you!'\n")
                return True, 1
            else:
                input("\nCustomer: 'Umm...Not what I wanted, but I'll take it I guess...'\n")
                return True, -1
        elif self.pick == 1:
            if self.freshness == food.freshness:
                input("\nCustomer: 'Just what I wanted! Thank you!'\n")
                return True, 1
            else:
                input("\nCustomer: 'Umm...Not what I wanted, but I'll take it I guess...'\n")
                return True, -1
        elif self.pick == 2:
            if self.size == food.size:
                input("\nCustomer: 'Just what I wanted! Thank you!'\n")
                return True, 1
            else:
                input("\nCustomer: 'Umm...Not what I wanted, but I'll take it I guess...'\n")
                return True, -1




class FoodCreator: #creates & shows the name, freshness, and size of food
    def __init__(self, name, freshness, size):
        self.name = name
        self.freshness = freshness
        self.size = size

    def show(self):
        return f"{self.name} | {self.freshness} | {self.size}"

def randomFood(): #randomly generates food item and appends it to list
    nameList = ["Hotdog", "Tuna Melt", "Sloppy Joe", "Meatball Sub", "Lobster Roll", "Cheesesteak", "Beef Stroganoff", "Lasagna", "Burrito", "Meatloaf", "Clam Chowder"]
    freshnessList = ["Fresh", "Day-Old", "Stale", "Spoiled", "Toxic"]
    sizeList = ["Jumbo", "Colossal", "Half-Eaten", "Personal-Sized", "Bite-Sized"]

    newFood = FoodCreator(random.choice(nameList), random.choice(freshnessList), random.choice(sizeList))
    foodList.append(newFood)

def randomCustomer():
    nameList = ["Hotdog", "Tuna Melt", "Sloppy Joe", "Meatball Sub", "Lobster Roll", "Cheesesteak", "Beef Stroganoff", "Lasagna", "Burrito", "Meatloaf", "Clam Chowder"]
    freshnessList = ["Fresh", "Day-Old", "Stale", "Spoiled", "Toxic"]
    sizeList = ["Jumbo", "Colossal", "Half-Eaten", "Personal-Sized", "Bite-Sized"]
    pickList = (0,1,2)

    for i in range(0, random.randint(1,5)):
        newCustomer = CustomerCreator(random.choice(nameList), random.choice(freshnessList), random.choice(sizeList), random.choice(pickList))
        customerList.append(newCustomer)

def showFood():
    if len(foodList) == 0:
        print("(No food left in inventory)")
    for x in range(0, len(foodList)):
        print(f"{x}: {foodList[x].show()}")

currentDay = 0
happiness = 5
foodList = []
randomFood()
randomFood()
randomFood()
#print(foodList)
customerList = []
#randomCustomer()
#print(customerList)

input("Welcome to the Dumpster Delicacies Tycoon!\n==========================================")
playerChoice = int(input(""""What would you like to do?"
0: View Instructions
1: Play
Enter Here: """))
if playerChoice == 0:
    print("""\nBy day you are a food cart operator, selling your Dumpster Delicacies to customers.
By night you are a dumpster diver, scrounging for delicacies to sell in the day.

The Customer Happiness Score ranges from 0 to 10:
-----------------------------------------------------------------------
Correct Delicacy Served: +1 Happiness
Decline to Serve with Inventory: +0 Happiness
Incorrect Delicacy Served: -1 Happiness
Decline to Serve with Empty Inventory: -1 Happiness
-----------------------------------------------------------------------
Win: Customer Happiness Score reaches 10
Lose: Customer Happiness Score reaches 0
Lose: 10 or more delicacies are in your inventory
-----------------------------------------------------------------------
Danger Scale (BEWARE THE BEAVERS)
-----------------------------------------------------------------------
Each night comes with a Danger Scale that ranges from 1-5
1: 5% chance of the Beavers showing up
5: 75% chance of the Beavers showing up
Choose wisely whether you want to go dumpster diving…
-----------------------------------------------------------------------
GOOD LUCK!
""")
    input("Press ENTER to start game")
    input("\n=============\nSTARTING GAME\n=============\n")
elif playerChoice == 1:
    input("\n=============\nSTARTING GAME\n=============\n")


while True:
    if len(foodList) > 10:
        print("""GAME OVER: HEALTH INSPECTOR SHUTDOWN
Your inventory contains more than 10 items
Your food cart was deemed a health hazard and has been closed down!""")
        sys.exit()

    input(f"Morning {currentDay} \n---------")
    randomCustomer()
    input(f"There are {len(customerList)} people visiting this morning.\n")

    while(len(customerList) > 0):
        customerList[0].preference()
        print("--------Daily Menu--------")
        showFood()
        print("(-5 to decline)")
        print("----------------------------")
        foodInput = int(input("(Which delicacy would suit this person?): "))

        if foodInput == -5:
            if len(foodList) == 0:
                input("\nCustomer: 'You don't have any more delicacies?! Unbelievable!\n")
                happiness -= 1
                if happiness <= 0:
                    print("""GAME OVER: UNHAPPY CUSTOMERS
Your happiness score dropped to 0!
You have no more loyal customers!""")
                    sys.exit()
            else:
                input("\nCustomer: 'I understand. See you next time.'\n")
        else:
            was_correct, score_change = customerList[0].check(foodList[foodInput])
            happiness += score_change
            if was_correct:
                foodList.pop(foodInput)
            
            if happiness <= 0:
                print("""GAME OVER: UNHAPPY CUSTOMERS
Your happiness score dropped to 0!
You have no more loyal customers!""")
                sys.exit()
            elif happiness >= 10:
                print("""YOU WIN
Your happiness score reached 10!
Dumpster Delicacies is a successful franchise!""")
                sys.exit()
        
        input("(Onto the next customer...)\n")
        customerList.pop(0)
    else:
        input("(No more customers left)\n")
        input(f"Customer Happiness Score: {happiness}\n")
        while True:
            input(f"Night {currentDay}\n-------")
            input("(I need to check the dumpsters...)")
            danger_scale = random.randint(1,5)
            print(f"(The dumpster has a Danger Scale of {danger_scale}/5 tonight.)")
            choice = input("(Should I risk scavenging it? (Y/N)):").lower()

            if choice == "y":
                found = random.randint(1,4)
                for i in range(0, found):
                    randomFood()
                input(f"\n(Awesome! I found {found} delicacies tonight!)\n")

                beaverChance = {1:5, 2:10, 3:25, 4:50, 5:75} #percent chance of beavers showing up
                roll = random.randint(1,100)

                if roll <= beaverChance[danger_scale]:
                    input("*CHOMP CHOMP*")
                    input("(Oh no, the Beavers have shown up...)\n")
                    if len(foodList) > 0:
                        stolen = random.randint(1, max(1,len(foodList))// 2 +1)
                        for i in range(stolen):
                            randomInventoryPull = random.randint(0,len(foodList) -1)
                            foodList.pop(randomInventoryPull)

                        input(f"(Yikes...I should have stayed home...The Beavers stole {stolen} of my delicacies...)\n")
                    else:
                        input(f"(The Beavers ransacked my food cart...Luckily it was already empty to begin with...)\n")

                else:
                    input("(Phew...looks like no Beavers tonight...)\n")

            elif choice == "n":
                input("(The Beavers are pretty scary...I think I'll stay home tonight...)\n")

            print("---------Inventory---------")
            showFood()
            print("----------------------------\n")
            input("(Let's go to bed.)\n")
            currentDay += 1
            break