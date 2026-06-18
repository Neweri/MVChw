import json
import os


class ShoeModel:
    all_shoes = []

    def __init__(self, shoe_id):
        self.__shoe_id = shoe_id
        self.__shoe_data = {}
        ShoeModel.all_shoes.append({shoe_id: self.__shoe_data})
        self.load_json()

    @property
    def shoe_id(self):
        return self.__shoe_id

    @property
    def shoe_data(self):
        return self.__shoe_data

    def load_json(self):
        os.makedirs('data', exist_ok=True)
        try:
            with open(rf'data\{self.__shoe_id}_shoe.json', 'r', encoding='utf-8') as file:
                data = json.load(file)
                self.__shoe_data.clear()
                self.__shoe_data.update(data)
        except Exception:
            pass

    def save_json(self):
        os.makedirs('data', exist_ok=True)
        with open(rf'data\{self.__shoe_id}_shoe.json', 'w', encoding='utf-8') as file:
            json.dump(self.__shoe_data, file, ensure_ascii=False, indent=4)

    def add_shoe(self, shoe_type, kind, color, price, manufacturer, size):
        if shoe_type not in ['мужская', 'женская']:
            return False

        data = {
            'type': shoe_type,
            'kind': kind,
            'color': color,
            'price': price,
            'manufacturer': manufacturer,
            'size': size
        }
        self.__shoe_data.update(data)
        self.save_json()
        return True

    def update_shoe(self, **kwargs):
        if 'type' in kwargs and kwargs['type'] not in ['мужская', 'женская']:
            return False
        if 'price' in kwargs and kwargs['price'] <= 0:
            return False
        if 'size' in kwargs and kwargs['size'] <= 0:
            return False

        self.__shoe_data.update(kwargs)
        self.save_json()
        return True

    def clear_data(self):
        self.__shoe_data.clear()
        self.save_json()

    @classmethod
    def save_all_shoes_data(cls):
        os.makedirs('data', exist_ok=True)
        with open(rf'data/all_shoes_data.json', 'w', encoding='utf-8') as file:
            json.dump(cls.all_shoes, file, ensure_ascii=False, indent=4)

    def get_shoe_info(self):
        return self.__shoe_data

    def get_price(self):
        return self.__shoe_data.get('price', 0)
