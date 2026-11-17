import datetime

class Rental:

    def __init__(self,rental_id,costumer_name,bike_id\
        ,start_datetime,expected_return_datetime\
            ,actual_return_datetime,total_price,late_fee,status):
            self.rental_id = rental_id
            self.costumer_name = costumer_name
            self.bike_id = bike_id
            self.start_datetime = start_datetime
            self.expected_return_datetime = expected_return_datetime
            self.actual_return_datetime = actual_return_datetime
            self.total_price = total_price
            self.late_fee = late_fee
            self.status = status
    
    def complete_rental(self,return_date_time,late_fee):
        self.actual_return_datetime = return_date_time
        self.late_fee = late_fee
    
    def to_dict():
        expected_datetime = datetime.datetime.\
            strptime(self.expected_return_datetime,"%Y-%m-%dT%H:%M:%S")
        actual_datetime = datetime.datetime.\
            strptime(self.actual_return_datetime,"%Y-%m-%dT%H:%M:%S")
        return {"rental_id":self.rental_id,
            "costumer_name":self.costumer_name,
            "bike_id":self.bike_id,
            "start_datetime":self.start_datetime,
            "expected_return_datetime":expected_datetime,
            "actual_return_datetime":actual_datetime,
            "total_price":self.total_price,
            "late_fee":self.late_fee,
            "status":self.status}
    
    @classmethod
    def from_dict(cls,data):
        expected_datetime = datetime.datetime\
            .strftime("%Y-%m-%dT%H:%M:%S")
        actual_datetime = datetime.datetime\
            .strftime("%Y-%m-%dT%H:%M:%S")
        return Rental(data["rental_id"],
            data["costumer_name"],
            data["bike_id"],
            data["start_datetime"],
            expected_datetime,
            actual_datetime,
            data["total_price"],
            data["late_fee"],
            data["status"])
        
        