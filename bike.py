class Bike:
    
    def __init__(self,bike_id,model,bike_type,\
        hourly_price,daily_price,is_available,is_operational):
        self.__bike_id = bike_id
        self.__model = model
        self.__bike_type = bike_type
        self.__hourly_price = hourly_price
        self.__daily_price = daily_price
        self.__is_available = is_available
        self.__is_operational = is_operational
    
    def set_available(self,status):
        self.__is_available = status

    def set_operational(self,status):
        self.__is_operational = status

    @property
    def bike_id(self):
        return self.__bike_id
    
    @bike_id.setter
    def bike_id(self,value):
        self.__bike_id = value

    @property
    def model(self):
        return self.__model
    
    @model.setter
    def model(self,value):
        self.__model = value

    @property
    def bike_type(self):
        return self.__bike_type
    
    @bike_type.setter
    def bike_type(self,value):
        self.__bike_type = value

    @property
    def hourly_price(self):
        return self.__hourly_price
    
    @hourly_price.setter
    def hourly_price(self,value):
        self.__hourly_price = value

    @property
    def daily_price(self):
        return self.__daily_price
    
    @daily_price.setter
    def daily_price(self,value):
        self.__daily_price = value

    @property
    def is_available(self):
        return self.__is_available
    
    @is_available.setter
    def is_available(self,value):
        self.__is_available = value

    @property
    def is_operational(self):
        return self.__is_operational
    
    @is_operational.setter
    def is_operational(self,value):
        self.__is_operational = value
    def to_dict(self):
        return {"bike_id":self.__bike_id,"model":self.__model,\
            "bike_type":self.__bike_type,"hourly_price":self.__hourly_price,\
                "daily_price":self.__daily_price,"is_available":self.__is_available,\
                    "is_operational":self.__is_operational}
                    
    @classmethod
    def from_dict(cls,data):
        return Bike(data["bike_id"],data["model"],\
            data["bike_type"],data["hourly_price"],\
                data["daily_price"],data["is_available"],data["is_operational"])