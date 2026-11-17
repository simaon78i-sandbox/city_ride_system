import json

class DataManager:
    
    def write_into_file(file_path,data):
        with open(file_path,"w",encoding="utf-8") as js:
            for obj in data:
                json.dump(data.to_dict(),js,indent=2)

    def read_from_file(file_path):
        with open(file_path,"r",encoding="utf-8") as js:
            data = json.load(js)
            new_format = []
            for dictionary in data:
                new_format.append(dictionary.from_dict())
            return new_format