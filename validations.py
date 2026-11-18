import datetime

class Validations:
    
    def validate_input(user_input):
        try:
            return user_input.split(",")
        except ValueError:
            raise ValueError("wrong format!! ")

    def validate_id(object_id,parameter):
        if not object_id.startswith(parameter) or\
            not object_id[1:].isdigit():
            raise ValueError("bike id in the wrong format! ")
    
    def validate_name(costumer_name):
        if not costumer_name:
            raise ValueError("costumer name cannot be empty! ")
    
    def validate_date_time(date_time):
        try:
            date_time = datetime.datetime.\
                strptime(date_time,"%Y-%m-%dT%H:%M:%S")
        except ValueError:
            raise ValueError("date in the wrong format! ")
        if date_time < datetime.datetime.now():
            raise ValueError("date cannot be in the past! ")  

    def validate_expected_after_start(start_datetime,expected_datetime):
        diff = expected_datetime-start_datetime
        if diff<datetime.timedelta(minutes=0):
            raise ValueError("return time cannot be before start!") 
    
    def validate_bike_active_and_working(bike):
        if not bike.is_available or not bike.is_operational:
            raise ValueError("this bikes aren't available! ")

    def validate_bike_type(bike_type):
        if not bike_type in ["Mountain","Regular","Electric"]:
            raise ValueError("bike type can only be (Mountain,Electric,Regular)")
    
    def validate_price(price):
        raise_flag = False
        try:
            int(price)
        except ValueError:
            raise_flag = True
        if not raise_flag and int(price) <0:
            raise_flag = True
        if raise_flag:
            raise ValueError("price cannot be negative! ")
        
    def validate_bike_model(model):
        if not model:
            raise ValueError("model name cannot be empty!")

            

