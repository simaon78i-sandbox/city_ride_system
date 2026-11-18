import json
from rental import Rental
from bike import Bike

class DataManager:
    
    def write_into_file(file_path,data):
        with open(file_path,"w",encoding="utf-8") as js:
            json.dump([obj.to_dict() for obj in data],js,indent=2)

    def read_from_file(file_path):
        with open(file_path,"r",encoding="utf-8") as js:
            data = json.load(js)
            new_format = []
            for dictionary in data:
                if file_path == "bikes.json":
                    new_format.append(Bike.from_dict(dictionary))
                else:
                    new_format.append(Rental.from_dict(dictionary))
            return new_format