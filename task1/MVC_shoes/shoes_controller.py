from shoes_model import ShoeModel
from shoes_view import ShoesView

def check_access_role(user_role, available_roles):
    if user_role not in available_roles:
        return False
    return True

class ShoesController:
    IS_SUPERUSER = 'is_superuser'
    IS_STAFF = 'is_staff'
    USER_OWNER = 'user_owner'
    GUEST = 'guest'

    def __init__(self, shoe_id):
        self.model = ShoeModel(shoe_id)

    def get_default_action(self):
        return 'Добро пожаловать на главную страницу'

    def get_shoes_auth(self, user_role=GUEST, available_roles=(IS_SUPERUSER, IS_STAFF, USER_OWNER)):
        access_check = check_access_role(user_role, available_roles)
        if not access_check:
            return 'Forbidden'
        if self.model.shoe_data:
            return self.model.shoe_data
        return None

    def get_shoe_type(self):
        shoe_type = []
        data = self.model.shoe_data
        if data:
            for item in data:
                shoe_type.append(item['shoe_type'])
            return shoe_type
        return None

    def get_price(self):
        price = []
        data = self.model.shoe_data
        if data:
            for item in data:
                price.append(item['price'])
            return price
        return None

    def get_size(self):
        size = []
        data = self.model.shoe_data
        if data:
            for item in data:
                size.append(item['size'])
            return size
        return None

    def get_kind(self):
        kind = []
        data = self.model.shoe_data
        if data:
            for item in data:
                kind.append(item['kind'])
            return kind
        return None

    def get_color(self):
        color = []
        data = self.model.shoe_data
        if data:
            for item in data:
                color.append(item['color'])
            return color
        return None

    def get_manufacturer(self):
        manufacturer = []
        data = self.model.shoe_data
        if data:
            for item in data:
                manufacturer.append(item['manufacturer'])
            return manufacturer
        return None

    def get_all_data_list(self, user_role, available_roles=(IS_SUPERUSER, IS_STAFF, USER_OWNER)):
        access_check = check_access_role(user_role, available_roles)
        if not access_check:
            return 'Forbidden'
        return self.get_shoe_type(), self.get_price(), self.get_size(), self.get_kind(), self.get_color(), self.get_manufacturer()

    def add_shoe(self, shoe_type, price, size, kind, color, manufacturer, user_role=GUEST, available_roles=(IS_STAFF,)):
        access_check = check_access_role(user_role, available_roles)
        if not access_check:
            return 'Forbidden'
        if not isinstance(price, int):
            return False
        if not isinstance(size, int):
            return False
        if not 0 < price:
            return False
        if not 32 < size or size > 44:
            return False
        self.model.add_shoe(shoe_type, kind, color, price, manufacturer, size)
        return True


