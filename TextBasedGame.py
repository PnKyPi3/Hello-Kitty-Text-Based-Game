# Kelli Snowden

# Instructions
def show_instructions():
    print("✨Welcome to Hello Kitty and the Lost Star Key!✨")
    print("Explore the magical Sanrio Island 🌸 and collect all 6 sacred items!")
    print("Defeat Kuromi by entering her Haunted Mansion with all items!")
    print("Use the Star Key ⭐ to close the portal and restore peace to the Island!💖")
    print()
    print("Move Commands: go North, go South, go East, go West")
    print("Item command: get item")
    print()

def show_status(current_room, inventory, rooms):
    print("You are in", current_room)
    print("Inventory:", inventory)

    if "item" in rooms[current_room]:
        print("You see the", rooms[current_room]["item"])

    print("-" * 40)

# Dictionary
def main():
    rooms = {
        "Hello Kitty's Cabin": {
            "North": "Cinnamoroll's Bakery",
            "South": "Pompompurin's Sweet Shop",
            "East": "Kiki & Lala's Star",
            "West": "My Melody's Clothes Shop"
        },

        "My Melody's Clothes Shop": {
            "East": "Hello Kitty's Cabin",
            "item": "Pink Bow Battle Armor"
        },

        "Pompompurin's Sweet Shop": {
            "North": "Hello Kitty's Cabin",
            "East": "Keroppi's Lilly Pad",
            "item": "Mystic Caramel Ring",
        },

        "Keroppi's Lilly Pad": {
            "West": "Pompompurin's Sweet Shop",
            "item": "Spirit of the Pond Amulet",
        },

        "Cinnamoroll's Bakery": {
            "South": "Hello Kitty's Cabin",
            "East": "Aggretsuko's Mountain",
            "item": "Healing Cupcake",
        },

        "Aggretsuko's Mountain": {
            "West": "Cinnamoroll's Bakery",
            "item": "Raging Ember Wand",
        },

        "Kiki & Lala's Star": {
            "West": "Hello Kitty's Cabin",
            "North": "Kuromi's Haunted Mansion",
            "item": "Star Key",
        },

        "Kuromi's Haunted Mansion": {
            "South": "Kiki & Lala's Star",
        }
    }

    current_room = "Hello Kitty's Cabin"
    inventory = []

    show_instructions()
    while True:
        show_status(current_room, inventory, rooms)
        move = input("Enter your move: ")
        if move.startswith("go "):
            direction = move.split()[1].capitalize()

            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
            else:
                print("You can't go that way!")

        elif move == "get item":
            if "item" in rooms[current_room]:
                item = rooms[current_room]["item"]
                inventory.append(item)
                del rooms[current_room]["item"]
                print(item, "collected!")
            else:
                print("There is no item in this room.")

        else:
            print("Invalid command!")

        if current_room == "Kuromi's Haunted Mansion":
            if len(inventory) == 6:
                print("🌟 Congratulations! 🌟")
                print("You found all 6 sacred items and used the Lost Star Key!")
                print("Kuromi has been defeated and peace is restored to Sanrio Island! 💖")
            else:
                print("💀 Oh no! 💀")
                print("You entered Kuromi's Haunted Mansion too soon...")
                print("Kuromi's darkness has taken over Sanrio Island!")

            print("Thanks for playing Hello Kitty and the Lost Star Key!")
            break
main()



