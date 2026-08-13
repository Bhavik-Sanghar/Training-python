class Player:
    def __init__(self, name):
        self.name = name
        self.hp = 100
        self.gold = 50
        self.inventory = []
        self.room = 1

class Room:
    def __init__(self, number, item):
        self.number = number
        self.item = item
name = input("Enter your name- ")
player = Player(name)

# what rooms contains
rooms = {
    1: Room(1, "Exit"),
    2: Room(2, "Gold"),
    3: Room(3, "Trap"),
    4: Room(4, "Potion"),
    5: Room(5, "Key"),
    6: Room(6, "gold"),
    7: Room(7, "Gold"),
    8: Room(8, "Treasure")
}
#each rooms internal connections
connections = {
    1: {"East": 2},
    2: {"West": 1, "East": 3, "North": 4, "South": 5},
    3: {"West": 2},
    4: {"South": 2},
    5: {"North": 2, "South": 6},
    6: {"North": 5, "East": 7},
    7: {"West": 6, "East": 8},
    8: {"West": 7}
}

print("=== Game Started ===")
print("Welcome", player.name)
while True:
    print("You are in Room", player.room)
    print("HP:", player.hp)
    print("Gold:", player.gold)
    print("Inventory:", player.inventory)

    item = rooms[player.room].item

    if item == "Gold":
        player.gold += 30
        print("you have found the 30 Gold")
        rooms[player.room].item = None

    elif item == "Trap":
        player.hp -= 20
        print("trap HP is decreased -20")
        rooms[player.room].item = None

    elif item == "Potion":
        player.hp += 30
        print("potion HP is increased +30")
        rooms[player.room].item = None

    elif item == "Key":
        player.inventory.append("Key")
        print("you found a key")
        rooms[player.room].item = None

    elif item == "Treasure":
        player.inventory.append("Treasure")
        print("You found the Treasure!")
        rooms[player.room].item = None

    if player.hp <= 0:
        print("you lost this game")
        break

    if player.room == 1 and "Treasure" in player.inventory:
        print("Congratulationssssss!!! you win the game")
        break

    print(" \nYou can go to this direction:")

#checking the available direction
    for direction in connections[player.room]:
        print("-",direction)

#does this direction is valid or not
    choiced_dir = input("Choose direction: ").capitalize()
    if choiced_dir in connections[player.room]:
        next_room = connections[player.room][choiced_dir]

        if next_room == 6 and "Key" not in player.inventory:
            print("room 6 has been locked. you need a key to unlock the room.")
        else:
            player.room = next_room
            print("you moved to this room", choiced_dir)
    else:
        print(" You cant go there", choiced_dir, "from this room.")