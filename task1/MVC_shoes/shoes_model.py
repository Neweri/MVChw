import json


class ShoeModel:
    all_shoes = []

    def __init__(self, shoe_id):
        self.__shoe_id = shoe_id
        self.__shoe_data = []
        ShoeModel.all_shoes.append({shoe_id: self.__shoe_data})

    @property
    def shoe_id(self):
        return self.__shoe_id

    @property
    def shoe_data(self):
        return self.__shoe_data

    def add_shoe(self, shoe_type, kind, color, price, manufacturer, size):
        data = {}
        data['shoe_type'] = shoe_type
        data['kind'] = kind
        data['color'] = color
        data['price'] = price
        data['manufacturer'] = manufacturer
        data['size'] = size
        self.shoe_data.append(data)

    def clear_data(self):
        self.shoe_data.clear()

    def update_json(self):
        try:
            with open(rf'shoes_data\{self.__shoe_id}.json', 'r', encoding='utf-8') as file:
                data = json.load(file)
            print(data)
            self.shoe_data.append(data)
        except Exception as ex:
            print(ex)
        with open(rf'shoes_data\{self.__shoe_id}.json', 'w', encoding='utf-8') as file:
            json.dump(self.shoe_data, file, ensure_ascii=False, indent=4)

    @classmethod
    def save_all_shoes_data(cls):
        with open(rf'shoes_data/all_shoes_data.json', 'w', encoding='utf-8') as file:
            json.dump(cls.all_shoes, file, ensure_ascii=False, indent=4)

    def calculate_average_price(self):
        overall_score = 0
        for price in self.shoe_data:
            overall_score += price['price']
        return round(overall_score / len(self.shoe_data), 2)

