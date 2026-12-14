

class FridgeObject:
    type_of_entity = None

    def __init__(self):
        type_of_entity=self.type_of_entity 

class Socket(FridgeObject):
    voltage = 0, 

    def __init__(self):
        voltage = self.voltage,

class Food(FridgeObject):
    name = None,
    quantity = 0,
    temperature = self.teperature

    def __init__(self):
        name = self.name 
        quantity = self.quantity
    
class  Fridge(FridgeObject):
    model = None,
    capacity_limit = 10,
    mode = None,
    foods = []
        
    def __init__(self):
        model = self.model
        capacity=self.capacity  
        foods = self.foods

    def put_to_fridge(self):
        if self.capacity_limit>0:
            foods.append(food)
            self.capacity_limit-=1
            print(f"Еда успешно помещена в холодильник!")
        else:
            print(f"Нет свободных мест для {food}!")    

    def freze(self):
        for f in foods:
          if f["temperature"] > 5:
              print("Предупреждение о перегреве холодильника. Ваша температура выше положеных на" + f["temperature"]-5) 

              if f["temperature"]< -50:
                  print("Предупреждение о переохлождение холодильника. Ваша температура ниже положеных на" + f["temperature"]-5)
         