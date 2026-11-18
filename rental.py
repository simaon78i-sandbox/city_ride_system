import datetime

class Rental:

    def __init__(self,rental_id,customer_name,bike_id\
        ,start_datetime,expected_return_datetime\
            ,actual_return_datetime,total_price,late_fee,status):
            self.__rental_id = rental_id
            self.__customer_name = customer_name
            self.__bike_id = bike_id
            self.__start_datetime = start_datetime
            self.__expected_return_datetime = expected_return_datetime
            self.__actual_return_datetime = actual_return_datetime
            self.__total_price = total_price
            self.__late_fee = late_fee
            self.__status = status

    def complete_rental(self,return_date_time,late_fee):
        self.__actual_return_datetime = return_date_time
        self.__late_fee = late_fee

    def to_dict(self):
        expected_datetime = self.__expected_return_datetime.strftime("%Y-%m-%dT%H:%M:%S")
        actual_datetime = self.__actual_return_datetime
        if actual_datetime!="":
            actual_datetime = self.__actual_return_datetime.strftime("%Y-%m-%dT%H:%M:%S")
        start_datetime = self.__start_datetime.strftime("%Y-%m-%dT%H:%M:%S")
        return {"rental_id":self.__rental_id,
            "customer_name":self.__customer_name,
            "bike_id":self.__bike_id,
            "start_datetime":start_datetime,
            "expected_return_datetime":expected_datetime,
            "actual_return_datetime":actual_datetime,
            "total_price":self.__total_price,
            "late_fee":self.__late_fee,
            "status":self.__status}
    
    @property
    def rental_id(self):
        return self.__rental_id
    
    @rental_id.setter
    def rental_id(self,value):
        self.__rental_id = value

    @property
    def customer_name(self):
        return self.__customer_name
    
    @customer_name.setter
    def customer_name(self,value):
        self.__customer_name = value

    @property
    def bike_id(self):
        return self.__bike_id
    
    @bike_id.setter
    def bike_id(self,value):
        self.__bike_id = value

    @property
    def start_datetime(self):
        return self.__start_datetime
    
    @start_datetime.setter
    def start_datetime(self,value):
        self.__start_datetime = value

    @property
    def expected_return_datetime(self):
        return self.__expected_return_datetime
    
    @expected_return_datetime.setter
    def expected_return_datetime(self,value):
        self.__expected_return_datetime = value

    @property
    def actual_return_datetime(self):
        return self.__actual_return_datetime
    
    @actual_return_datetime.setter
    def actual_return_datetime(self,value):
        self.__actual_return_datetime = value

    @property
    def total_price(self):
        return self.__total_price
    
    @total_price.setter
    def total_price(self,value):
        self.__total_price = value

    @property
    def late_fee(self):
        return self.__late_fee
    
    @late_fee.setter
    def late_fee(self,value):
        self.__late_fee = value

    @property
    def status(self):
        return self.__status
    
    @status.setter
    def status(self,value):
        self.__status = value
    
    @classmethod
    def from_dict(cls,data):
        expected_datetime = datetime.datetime.strptime\
            (data["expected_return_datetime"],"%Y-%m-%dT%H:%M:%S")
        actual_datetime = ""
        if data["actual_return_datetime"]:
            actual_datetime = datetime.datetime.strptime\
                (data["actual_return_datetime"],"%Y-%m-%dT%H:%M:%S")
        start_datetime = datetime.datetime.strptime\
            (data["start_datetime"],"%Y-%m-%dT%H:%M:%S")
        return Rental(data["rental_id"],
            data["customer_name"],
            data["bike_id"],
            start_datetime,
            expected_datetime,
            actual_datetime,
            data["total_price"],
            data["late_fee"],
            data["status"])
        
        