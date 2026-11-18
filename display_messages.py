class DisplayMessages:
    
    def main_menu():
        return """
       ==================
        City Ride System
       ==================
        1.Rental System
        2.Reports System
        3.Bike System
        4.Exit
        please choose option:
        
        """
    
    def rental_menu():
        return """
        ===================
           Rental System
        ===================
        1.Create Rental
        2.Check bike availability
        3.Find rent by id
        4.Find all rents by costumer name
        5.Find all active rents 
        6.Return bike and finish rent
        7.Calculate rent price
        8.Exit
        please choose:
        
        """
    
    def Reports_menu():
        return """
        ==================
             Reports
        ==================
        1.Total number of rents
        2.Total all completed rents
        3.Total revenue
        4.Total fee
        5.Most rents made costumer
        6.Most rented bike
        7.Average rent price
        8.Exit
        please choose:

        """

    def Bike_menu():
        return """
        ==================
            Bike System
        ==================
        1.Show all bikes
        2.Search bike by id
        3.Show all available bikes
        4.Add new bike
        5.Update bike
        6.Report operational/broken 
        7.Exit
        please choose:

        """

    def display_id_request():
        return "please enter id: "

    def display_create_rental_message():
        return "please enter: <your name>,<bike id>,<return time(yyyy-mm-ddThh:mm:ss)>"

    def show_rentals(rentals):
        display =""
        for rental in rentals:
            rental = rental.to_dict()
            display +=f"""
            ===rent===
            rental id:{rental["rental_id"]},
            customer name:{rental["customer_name"]},
            bike id:{rental["bike_id"]},
            start datetime:{rental["start_datetime"]},
            expected return datetime:{rental["expected_return_datetime"]},
            actual return datetime:{rental["actual_return_datetime"]},
            total price:{rental["total_price"]},
            late fee:{rental["late_fee"]},
            status:{rental["status"]}
            
            """
        return display

    def show_bikes(bikes):
        display =""
        for bike in bikes:
            bike = bike.to_dict()
            display +=f"""
            ===bike===
            bike id:{bike["bike_id"]},
            model:{bike["model"]},
            bike type:{bike["bike_type"]},
            hourly price:{bike["hourly_price"]},
            daily price:{bike["daily_price"]},
            is available:{bike["is_available"]},
            is operational:{bike["is_operational"]}
                
            """
        return display

    def display_name_request():
        return "please enter customer name: "
    
    def add_bike_message():
        return "please enter: model,bike_type,hourly_price,daily_price "

    def update_message():
        return "enter what you want to update(model,bike type,hourly price,daily price)"
