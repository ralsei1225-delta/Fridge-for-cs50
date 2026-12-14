import time
from entities import Socket, Food, Fridge


def draw_Fridge(frame, status):
    print("\033[H\033[J", end="")
    print("Welcome to the refrigerator simulation!\n")
    print(frame)
    print(f"\n{status}")


def open_Fridge_door():
    frames = [
        """
       +----------------------+
       |  +--------------+    |
       |  |   FREEZER    |    |
       |  +--------------+    |
       |                      |
       |  +--------------+    |
       |  |              |    |
       |  | Fridge |    |
       |  |              |    |
       |  +--------------+    |
       +----------------------+
        """,
        """
       +----------------------+
      /  +--------------+     |
     /   |   FREEZER    |     |
    /    +--------------+     |
   /                         |
  /     +--------------+     |
 /      |              |     |
/       | Fridge |     |
        |              |     |
        +--------------+     |
       +----------------------+
        """,
        """
       +----------------------+
      /|  +--------------+    |
     / |  |   FREEZER    |    |
    /  |  +--------------+    |
   /  |                      |
  /   |  +--------------+    |
 /    |  |              |    |
/     |  | Fridge |    |
      |  |              |    |
      |  +--------------+    |
      +----------------------+
        """
    ]

    for frame in frames:
        draw_Fridge(frame, "The door is opening...")
        time.sleep(0.3)

    draw_Fridge(frames[-1], "The door is open")


def close_fridge_door():
    frames = [
        """
       +----------------------+
       |  +--------------+    |
       |  |   FREEZER    |    |
       |  +--------------+    |
       |                      |
       |  +--------------+    |
       |  |              |    |
       |  | Fridge |    |
       |  |              |    |
       |  +--------------+    |
       +----------------------+
        """,
        """
       +----------------------+
      /  +--------------+     |
     /   |   FREEZER    |     |
    /    +--------------+     |
   /                         |
  /     +--------------+     |
 /      |              |     |
/       | Fridge |     |
        |              |     |
        +--------------+     |
       +----------------------+
        """,
        """
       +----------------------+
      /|  +--------------+    |
     / |  |   FREEZER    |    |
    /  |  +--------------+    |
   /  |                      |
  /   |  +--------------+    |
 /    |  |              |    |
/     |  | Fridge |    |
      |  |              |    |
      |  +--------------+    |
      +----------------------+
        """
    ]

    for frame in reversed(frames):
        draw_Fridge(frame, "The door is closing...")
        time.sleep(0.3)


def main():
    my_socket = Socket(model="VGH-30", voltage="220V")

    foods = []

    my_fridge = Fridge(
        "Nvidia",  "Cooling", 5, foods
    )

    dishes = [
        "Borscht",
        "Pilaf",
        "Salad",
        "Soup",
        "Dumplings"
    ]

    while True:
        print("\n1. Open the refrigerator")
        print("0. Exit")

        command = input("\nChoose an action: ")

        if command == "0":
            break

        elif command == "1":
            open_Fridge_door()

            print("\nChoose a dish:\n")

            for i, dish in enumerate(dishes, 1):
                print(f"{i}. {dish}")

            choice = input("\nYour choice: ")
            counter = 0
            if choice.isdigit() and 1 <= int(choice) <= len(dishes):
                selected_dish = dishes[int(choice) - 1]

                food = Food(selected_dish, 2, 30)

                my_fridge.put_to_fridge(food)
                counter+=1
                print(f"\n{selected_dish} has been added to the refrigerator!")
                pick_one = input("\nDo you want to pick the food? (y/n): ")
                if(pick_one.lower() == "y"):
                    continue
                time.sleep(5)
                if food in foods:
                    print("Food is overcooled")
            else:
                print("\nInvalid choice!")

            time.sleep(1)
            close_fridge_door()

        else:
            print("Unknown command!")


main()