from pydoc import describe

class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
    def describe_restaurant(self):
        print(self.restaurant_name)
        print(self.cuisine_type)
    def open_restaurant(self):
        print(self.restaurant_name, " открыт!!!!")
Restaurant2 = Restaurant("КФС", "кентукская")
Restaurant3 = Restaurant("БургерКинг", "американская")
Restaurant4 = Restaurant("Сабвей", "европейская")
Restaurant2.describe_restaurant()
Restaurant3.describe_restaurant()
Restaurant4.describe_restaurant()