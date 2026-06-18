from shoe_model import ShoeModel
from shoe_view import ShoeView


def check_access_role(user_role, available_roles):
    if user_role not in available_roles:
        return False
    return True


class ShoeController:
    IS_SUPERUSER = 'is_superuser'
    IS_STAFF = 'is_staff'
    USER_OWNER = 'user_owner'
    GUEST = 'guest'

    def __init__(self, shoe_id):
        self.model = ShoeModel(shoe_id)

    def get_default_action(self):
        return 'Добро пожаловать в систему учета обуви'

    def get_shoe_info(self, user_role=GUEST, available_roles=(IS_SUPERUSER, IS_STAFF, USER_OWNER)):
        access_check = check_access_role(user_role, available_roles)
        if not access_check:
            return 'Forbidden'

        self.model.load_json()
        if self.model.shoe_data:
            return self.model.shoe_data
        return None

    def get_shoe_type(self):
        self.model.load_json()
        return self.model.shoe_data.get('type', None)

    def get_price(self):
        self.model.load_json()
        return self.model.shoe_data.get('price', None)

    def get_size(self):
        self.model.load_json()
        return self.model.shoe_data.get('size', None)

    def get_kind(self):
        self.model.load_json()
        return self.model.shoe_data.get('kind', None)

    def get_color(self):
        self.model.load_json()
        return self.model.shoe_data.get('color', None)

    def get_manufacturer(self):
        self.model.load_json()
        return self.model.shoe_data.get('manufacturer', None)

    def add_shoe(self, shoe_type, kind, color, price, manufacturer, size,
                 user_role=GUEST, available_roles=(IS_STAFF,)):
        access_check = check_access_role(user_role, available_roles)
        if not access_check:
            return 'Forbidden'
        if shoe_type not in ['мужская', 'женская']:
            return False
        if not isinstance(price, (int, float)) or price <= 0:
            return False
        if not isinstance(size, int) or size <= 0:
            return False

        result = self.model.add_shoe(shoe_type, kind, color, price, manufacturer, size)
        self.model.load_json()
        return result

    def update_shoe(self, user_role=GUEST, available_roles=(IS_STAFF,), **kwargs):
        access_check = check_access_role(user_role, available_roles)
        if not access_check:
            return 'Forbidden'

        if 'type' in kwargs and kwargs['type'] not in ['мужская', 'женская']:
            return False
        if 'price' in kwargs and (not isinstance(kwargs['price'], (int, float)) or kwargs['price'] <= 0):
            return False
        if 'size' in kwargs and (not isinstance(kwargs['size'], int) or kwargs['size'] <= 0):
            return False

        result = self.model.update_shoe(**kwargs)
        self.model.load_json()
        return result

    def delete_shoe_data(self, user_role=GUEST, available_roles=(IS_SUPERUSER,)):
        access_check = check_access_role(user_role, available_roles)
        if not access_check:
            return 'Forbidden'

        self.model.clear_data()
        return True



