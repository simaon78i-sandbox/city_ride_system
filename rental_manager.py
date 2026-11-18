from pricing_manager import PricingManager
from validations import Validations
from rental import Rental
import datetime
from data_manager import DataManager

class RentalManager:

    bikes_lst = DataManager.read_from_file("bikes.json")
    rental_lst = DataManager.read_from_file("rentals.json")
    price_executive = PricingManager()

    def create_rent(self,user_input):
        start_datetime = datetime.datetime.now()
        try:
            costumer_name,bike_id,expected_datetime = Validations.validate_input(user_input)
            Validations.validate_id(bike_id,"B")
            Validations.validate_name(costumer_name)
            Validations.validate_date_time(expected_datetime)
            expected_datetime = datetime.datetime.strptime(expected_datetime,"%Y-%m-%dT%H:%M:%S")
            Validations.validate_expected_after_start(start_datetime,expected_datetime)
        except ValueError as e:
            print(f"error:{e}")
            return
        else:
            if not self.is_bike_available(bike_id):
                print("bike are not available! ")
                return
        try:
            bike = self.find_bike(bike_id)
            Validations.validate_bike_active_and_working(bike)
        except ValueError as e:
            print(f"error:{e}")
            return
        else:
            price = self.price_executive.\
                calculate_rent_price(bike,start_datetime,expected_datetime)
            new_rental = Rental(self.get_next_rental_id(),\
                costumer_name,bike_id,start_datetime\
                    ,expected_datetime,"",price,0,"Active")
            self.rental_lst.append(new_rental)
            bike = self.find_bike(bike_id)
            self.bikes_lst[self.bikes_lst.index(bike)].set_available(False)
            DataManager.write_into_file("bikes.json",self.bikes_lst)
            DataManager.write_into_file("rentals.json",self.rental_lst)

    def edit_bike():
        ...

    def is_bike_available(self,bike_id):
        for bike in self.bikes_lst:
            if not bike.is_available and bike.bike_id==bike_id:
                return False
        return True
    
    def get_next_rental_id(self):
        return "R"+(str(int(self.rental_lst[-1].rental_id[1:])+1)).zfill(3)

    def check_bike_availability(self,user_choice):
        try:
            Validations.validate_id(user_choice,"B")
        except ValueError as e:
            print(f"error:{e}")
        else:
            return self.find_bike(user_choice).is_available

    def find_bike(self,bike_id):
        try:
            Validations.validate_id(bike_id,"B")
        except ValueError as e:
            print(f"error:{e}")
        try:
            return [bike for bike in self.bikes_lst if bike.bike_id == bike_id].pop(0)
        except IndexError:
            print("error:bike id didn't found")

    def find_rental(self,rent_id):
        try:
            Validations.validate_id(rent_id,"R")
        except ValueError as e:
            print(f"error:{e}")
        try:
            return [rent for rent in self.rental_lst if rent.rental_id == rent_id].pop(0)
        except IndexError:
            print("error:rent id didn't found")

    def find_rentals_for_costumer(self,name):
        try:
            Validations.validate_name(name)
        except ValueError as e:
            print(f"error:{e}")
        else:
            return [rent for rent in self.rental_lst if rent.customer_name == name]
    
    def find_all_active_rents(self):
        return [rent for rent in self.rental_lst if rent.status=="Active"]
    
    def finish_rent(self,rent_id):
        try:
            Validations.validate_id(rent_id,"R")
        except ValueError as e:
            print(f"error:{e}")
            return
        right_now = datetime.datetime.now()
        rent = self.find_rental(rent_id)
        rent_idx = self.rental_lst.index(rent)
        rent.actual_return_datetime=right_now
        if right_now>rent.expected_return_datetime:
            diff = right_now - rent.expected_return_datetime
            fee = self.price_executive.calculate_penalty(diff)
            rent.late_fee = fee
        rent.status = "Completed"
        self.rental_lst.pop(rent_idx)
        self.rental_lst.insert(rent_idx,rent)
        bike = self.find_bike(rent.bike_id)
        self.bikes_lst[self.bikes_lst.index(bike)].set_available(True)
        DataManager.write_into_file("rentals.json",self.rental_lst)
        DataManager.write_into_file("bikes.json",self.bikes_lst)

    def calculate_rent_price(self,rent_id):
        try:
            Validations.validate_id(rent_id,"R")
        except ValueError as e:
            print(f"error:{e}")
        else:
            rent = self.find_rental(rent_id)
            if not rent:
                return
            bike = self.find_bike(rent.bike_id)
            return self.price_executive.calculate_rent_price\
                (bike,rent.start_datetime,rent.expected_return_datetime)
            
        




    

