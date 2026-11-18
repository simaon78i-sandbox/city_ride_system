from data_manager import DataManager
from validations import Validations
from bike import Bike
from rental_manager import RentalManager
from display_messages import DisplayMessages

class BikeManager:
    rental_manager = RentalManager()
    bikes = rental_manager.bikes_lst

    def show_all_bikes(self):
        return self.bikes
    
    def search_bike_by_id(self,bike_id):
        return self.rental_manager.find_bike(bike_id)
    
    def show_only_available_bikes(self):
        return [bike for bike in self.bikes if bike.is_available]
    
    def update_bike(self,bike_id,model,bike_type,hourly_price,daily_price):
        try:
            bike = self.search_bike_by_id(bike_id)
            Validations.validate_bike_model(model)
            Validations.validate_bike_type(bike_type)
            Validations.validate_price(hourly_price)
            Validations.validate_price(daily_price)
        except ValueError as e:
            print(f"error:{e}")
        else:
            bike.model = model
            bike.bike_type = bike_type
            bike.hourly_price = hourly_price
            bike.daily_price = daily_price
            bike_idx = self.bikes.index(bike)
            self.bikes.pop(bike_idx)
            self.bikes.insert(bike_idx,bike)
            DataManager.write_into_file("bikes.json",self.bikes)
    
    def get_next_bike_id(self):
        return "B"+str(int(self.bikes[-1][1:])+1).zfill(3)

    def add_or_update_bike(self,user_choice,parameter):
        match parameter:
            case "add":
                try:
                    model,bike_type,hourly_price,daily_price = user_choice.split(",")
                except ValueError:
                    print("wrong format! ")
                else:
                    self.add_bike(model,bike_type,hourly_price,daily_price)

            case "update":
                try:
                    bike = self.search_bike_by_id(user_choice)
                except ValueError:
                    print("error: wrong format! ")
                else:
                    self.handle_update(bike)

    def handle_update(self,bike):
        updated_item = input(DisplayMessages.update_message())
        new_val = input("enter new value: ")
        match updated_item:
            case "model":
                self.update_bike(bike.bike_id,new_val\
                    ,bike.bike_type,bike.hourly_price,bike.daily_price)
            case "bike type":
                self.update_bike(bike.bike_id,bike.model\
                    ,new_val,bike.hourly_price,bike.daily_price)
            case "hourly price":
                try:
                    Validations.validate_price(new_val)
                except ValueError as e:
                    print(f"error:{e}")
                    return
                self.update_bike(bike.bike_id,bike.model\
                    ,bike.bike_type,int(new_val),bike.daily_price)
            case "daily price":
                try:
                    Validations.validate_price(new_val)
                except ValueError as e:
                    print(f"error:{e}")
                    return
                self.update_bike(bike.bike_id,bike.model\
                    ,bike.bike_type,bike.hourly_price,int(new_val))
            case _:
                print("wrong choice! ")

    def add_bike(self,model,bike_type,hourly_price,daily_price):
        try:
            Validations.validate_bike_model(model)
            Validations.validate_bike_type(bike_type)
            Validations.validate_price(hourly_price)
            Validations.validate_price(daily_price)
        except ValueError as e:
            print(f"error:{e}")
        else:
            new_bike = Bike(self.get_next_bike_id(),
                model,bike_type,int(hourly_price),int(daily_price),True,True)
            self.bikes.append(new_bike)
            DataManager.write_into_file("bikes.json",self.bikes)
    
    def get_next_bike_id(self):
        return "B"+str(int(self.bikes[-1].bike_id[1:])+1).zfill(3)
    
    def change_operational(self,bike_id):
        bike = self.search_bike_by_id(bike_id)
        if not bike:
            return
        bike_idx = self.bikes.index(bike)
        self.bikes[bike_idx].is_operational = \
            not self.bikes[bike_idx].is_operational
        DataManager.write_into_file("bikes.json",self.bikes)
        
        
