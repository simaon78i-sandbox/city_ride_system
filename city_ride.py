from rental_manager import RentalManager

class CityRide:
    rental_manager = RentalManager()
    def total_number_of_rentals(self):
        return len(self.rental_manager.rental_lst)

    def number_of_active_rentals(self):
        active_rents_counter = 0
        rents = self.rental_manager.rental_lst
        for rent in rents:
            active_rents_counter += 1 if rent.status =="Active" else 0
        return active_rents_counter
    
    def number_of_completed_rentals(self):
        completed_rents_counter = 0
        rents = self.rental_manager.rental_lst
        for rent in rents:
            completed_rents_counter += 1 if rent.status =="Completed" else 0
        return completed_rents_counter
    
    
    def total_income_from_rentals(self):
        total_price = 0
        rents = self.rental_manager.rental_lst
        for rent in rents:
            total_price += rent.total_price
        return total_price

    def total_fee(self):
        total_fee = 0
        rents = self.rental_manager.rental_lst
        for rent in rents:
            total_fee += rent.late_fee
        return total_fee

    
    def most_rented_costumer(self):
        costumer_rank = {}
        rents = self.rental_manager.rental_lst
        for rent in rents:
            costumer_rank[rent.costumer_name] =1 + costumer_rank.get(rent.costumer_name,0) 
        return max(costumer_rank.items(),key=lambda c:c[1])[0]

    def most_rented_bike(self):
        bike_rank = {}
        rents = self.rental_manager.rental_lst
        for rent in rents:
            bike_rank[rent.bike_id] =1 + bike_rank.get(rent.bike_id,0) 
        return max(bike_rank.items(),key=lambda b:b[1])[0]
        
    def rental_price_avg(self):
        rents = self.rental_manager.rental_lst
        sum_of_prices = 0
        for rent in rents:
            sum_of_prices+=rent.total_price
        return sum_of_prices/len(rents)