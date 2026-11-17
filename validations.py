import datetime

class Validations:
    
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
                strptime(date_time,"%Y-%m-%d %H:%M:%S")
        except ValueError:
            raise ValueError("date in the wrong format! ")
        if date_time < datetime.datetime.now():
            raise ValueError("date cannot be in the past! ")  

    def validate_expected_after_start(start_datetime,expected_datetime):
        diff = expected_datetime-start_datetime
        if diff<datetime.timedelta(minutes=0):
            raise ValueError("return time cannot be before start!") 