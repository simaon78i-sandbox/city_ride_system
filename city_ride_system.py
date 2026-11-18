from display_messages import DisplayMessages
from rental_manager import RentalManager
from city_ride import CityRide
from bike_manager import BikeManager

class CityRideSystem:

    rental_manager = RentalManager()
    reports_manager = CityRide()
    bike_manager = BikeManager()

    def rental_handler(self):
        user_input = ""
        while user_input != "8":
            user_input = input(DisplayMessages.rental_menu())
            match user_input:
                case "1":
                    user_choice = input(DisplayMessages.display_create_rental_message())
                    self.rental_manager.create_rent(user_choice)
                case "2":
                    user_choice = input(DisplayMessages.display_id_request())
                    print("status: ",self.rental_manager.check_bike_availability(user_choice))
                case "3":
                    user_choice = input(DisplayMessages.display_id_request())
                    rental = self.rental_manager.find_rental(user_choice)
                    if rental:
                        print(DisplayMessages.show_rentals([rental]))      
                case "4":
                    user_choice = input(DisplayMessages.display_name_request())
                    res = self.rental_manager.find_rentals_for_costumer(user_choice)
                    if res:
                        print(DisplayMessages.show_rentals(res))
                case "5":
                    print(DisplayMessages.show_rentals\
                        (self.rental_manager.find_all_active_rents()))
                case "6":
                    user_choice = input(DisplayMessages.display_id_request())
                    self.rental_manager.finish_rent(user_choice)
                case "7":
                    user_choice = input(DisplayMessages.display_id_request())
                    print("rental price: ",\
                        self.rental_manager.calculate_rent_price(user_choice))
                case "8":
                    ...
                case _:
                    print("wrong choice! ")

    def city_ride_handler(self):
        user_input = ""
        while user_input != "8":
            user_input = input(DisplayMessages.Reports_menu())
            match user_input:
                case "1":
                    print("total number of rents: ",\
                        self.reports_manager.total_number_of_rentals())
                case "2":
                    print("number of completed rents: ",\
                        self.reports_manager.number_of_completed_rentals())
                case "3":
                    print("total revenue: ",\
                        self.reports_manager.total_income_from_rentals())
                case "4":
                    print("Total fee: ",self.reports_manager.total_fee())
                case "5":
                    print("Most rents customer: ",\
                        self.reports_manager.most_rented_customer())
                case "6":
                    print("Most rented bike: ",self.reports_manager.most_rented_bike())
                case "7":
                    print("Average rent price is: ",self.reports_manager.rental_price_avg())
                case "8":
                    ...
                case _:
                    print("wrong choice! ")

    def bike_handler(self):
        user_input = ""
        while user_input != "7":
            user_input = input(DisplayMessages.Bike_menu())
            match user_input:
                case "1":
                    bikes = self.bike_manager.show_all_bikes()
                    print(DisplayMessages.show_bikes(bikes))
                case "2":
                    user_choice = input(DisplayMessages.display_id_request())
                    bike = self.bike_manager.search_bike_by_id(user_choice)
                    if bike:
                        print(DisplayMessages.show_bikes([bike]))
                case "3":
                    available_bikes = self.bike_manager.show_only_available_bikes()
                    print(DisplayMessages.show_bikes(available_bikes))
                case "4":
                    user_choice = input(DisplayMessages.add_bike_message())
                    self.bike_manager.add_or_update_bike(user_choice,"add")
                case "5":
                    user_choice = input(DisplayMessages.display_id_request())
                    self.bike_manager.add_or_update_bike(user_choice,"update")
                case "6":
                    user_choice = input(DisplayMessages.display_id_request())
                    self.bike_manager.change_operational(user_choice)
                case "7":
                    ...
                case _:
                    print("wrong choice! ")

        

def main():
    city_ride = CityRideSystem()
    user_input = ""
    while user_input != "4":
        user_input = input(DisplayMessages.main_menu())
        match user_input:
            case "1":
                city_ride.rental_handler()
            case "2":
                city_ride.city_ride_handler()
            case "3":
                city_ride.bike_handler()
            case "4":
                ...
            case _:
                print("wrong choice! ")
    

if __name__=="__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("bye")