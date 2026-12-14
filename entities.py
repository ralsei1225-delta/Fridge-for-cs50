import time

class FridgeObject:
    def __init__(self, type_of_entity):
        self.type_of_entity = type_of_entity

class Socket(FridgeObject):
    def __init__(self, model, voltage):
        super().__init__("Socket")
        self.model = model
        self.voltage = voltage

class Food(FridgeObject):
    def __init__(self, name, quantity, temperature):
        super().__init__("Food")
        self.name = name
        self.quantity = quantity
        self.temperature = temperature
        self.is_spoiled = False

class Fridge(FridgeObject):
    def __init__(self, model, mode, capacity_limit, foods=None):
        super().__init__("Fridge")
        self.model = model
        self.mode = mode
        self.capacity_limit = capacity_limit
        self.foods = foods if foods is not None else []

    def put_to_fridge(self, food):
        if len(self.foods) < int(self.capacity_limit):
            self.foods.append(food)
            print(f"{food.name}: Food has been successfully placed in the fridge!")
            return 1

        print(f"There is no space left for {food.name}!")
        return 0

    def freeze(self):
        for food in self.foods:
            if food.temperature > 5:
                difference = food.temperature - 5
                print(
                    f"Overheating warning! "
                    f"{food.name}: temperature is {difference}°C above the normal range."
                )

            elif food.temperature < -50:
                difference = -50 - food.temperature
                print(
                    f"Overcooling warning! "
                    f"{food.name}: temperature is {difference}°C below the normal range."
                )

            else:
                print(f"{food.name}: temperature is normal!")

    def livespan(self, food):
        if food in self.foods:
            print(f"{food.name} is being stored in the fridge...")
            time.sleep(60)

            print(f"{food.name} has been preserved in the fridge!")
            return "preserved"

        else:
            print(f"{food.name} is outside the fridge...")
            time.sleep(20)

            food.is_spoiled = True
            print(f"{food.name} has spoiled!")
            return "spoiled"

# import time
# class FridgeObject:
#     type_of_entity = None

#     def __init__(self, type_of_entity):
#         self.type_of_entity = type_of_entity 

# class Socket(FridgeObject):
#     model = None
#     voltage = 0, 

#     def __init__(self, model, voltage):
#         self.model = model
#         self.voltage = voltage

# class Food(FridgeObject):
#     name = None,
#     quantity = 0,
#     temperature = 16

#     def __init__(self, name, quantity, temperature):
#          self.name = name
#          self.quantity = quantity
    
# class  Fridge(FridgeObject):
#     model = None,
#     mode = None,
#     capacity_limit = 0,
#     foods = []
        
#     def __init__(self, model, mode, capacity_limit, foods):
#         self.model = model
#         self.mode = mode
#         self.capacity_limit = capacity_limit
#         self.foods = foods 
    
#     def put_to_fridge(self,food,capacity_limit=0):
#         if capacity_limit < 0:
#             self.foods.append(food)
#             self.capacity_limit -= 1
#             print(f"{food}Еда успешно помещена в холодильник!")
#             return 1
#         else:
#             print(f"Нет свободных мест для {food}!")    
#             return 0

#     def freeze(self):
#         for f in self.foods:
#           if f["temperature"] > 5:
#               print("Предупреждение о перегреве холодильника. Ваша температура выше положеных на" + f["temperature"]-5) 

#               if f["temperature"]< -50:
#                   print("Предупреждение о переохлождение холодильника. Ваша температура ниже положеных на" + f["temperature"]-5)
    
    #   test_food = Food("Kebab", 3, 60)
    # another_food = Food("Soup", 1, 21)
    # outside_food = Food("Pizza", 2, 30)
    # 
    #         
        # def livespan(self):
        #  for f in self.foods:

        #     print(f"{f} портиться...")
        #     time.sleep(20)
        #     print(f"{f} испортилась")
        # if(self.put_to_fridge):
        #     print(f"{f} еда замедлила срок годности")
        #     time.sleep(60)
        # else :
        #      print(f"{f} еда испортилась") 