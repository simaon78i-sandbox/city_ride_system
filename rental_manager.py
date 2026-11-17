from pricing_manager import PricingManager
from validations import Validations
from rental import Rental
import datetime

class RentalManager:
    bikes_lst = []
    rental_lst = []
    price_executive = PricingManager()

    def create_rent(self,costumer_name,bike_id,\
        expected_datetime):
        start_datetime = datetime.datetime.now()
        if not is_bike_available(bike_id):
            print("bike are not available! ")
            return
        try:
            Validations.validate_id(bike_id)
            Validations.validate_name(costumer_name)
            Validations.validate_date_time(start_datetime)
            Validations.validate_date_time(expected_datetime)
            Validations.validate_expected_after_start(start_datetime,expected_datetime)
        except ValueError as e:
            print(f"error:{e}")
        else:
            bike = find_bike(bike_id)
            price = self.price_executive.\
                calculate_rent_price(bike,start_datetime,expected_datetime)
            new_rental = Rental(get_next_rental_id(),\
                costumer_name,bike_id,start_datetime\
                    ,expected_datetime,"",price,0,"Active")
            self.rental_lst.append(new_rental)
            bike = find_bike(bike_id)
            self.bikes_lst[self.bikes_lst.index(bike)].set_available(False)

            

    def is_bike_available(self,bike_id,):
        for bike in self.bikes_lst:
            if not bike.is_available():
                return False
        return True
    
    def get_next_rental_id(self):
        return ("B"+str(int(self.rental_lst[-1].rental_id[1:])+1)).zfill(3)
    
    def find_bike(self,bike_id):
        return [bike for bike in self.bikes_lst if bike.bike_id == bike_id].pop(0)

    def find_rental(self,rent_id):
        return [rent for rent in self.rental_lst if rent.rent_id == rent_id].pop(0)

    def find_rentals_for_costumer(self,name):
        return [rent for rent in self.rental_lst if rent.costumer_name == name]
    
    def find_all_active_rents(self):
        return [rent for rent in self.rental_lst if rent.is_available=="Active"]
    
    def finish_rent(self,rent_id):
        right_now = datetime.datetime.now()
        rent = find_rental(rent_id)
        rent_idx = self.rental_lst.index(rent)
        rent.actual_datetime=right_now
        if right_now>rent.expected_datetime:
            diff = right_now - rent.expected_datetime
            fee = self.price_executive.calculate_penalty(diff)
            rent.late_fee = fee
        rent.status = "Completed"
        self.rental_lst.pop(rent_idx)
        self.rental_lst.insert(rent_idx,rent)
        bike = find_bike(rent.bike_id)
        self.bikes_lst[self.bikes_lst.index(bike)].set_available(True)        
        




    

