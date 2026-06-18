from recip_model import RecipeModel
from recip_view import RecipeView

def check_access_role(user_role, available_roles):
    if user_role not in available_roles:
        return False
    return True


class RecipeController:
    IS_SUPERUSER = 'is_superuser'
    IS_STAFF = 'is_staff'
    USER_OWNER = 'user_owner'
    GUEST = 'guest'

    def __init__(self, recipe_id):
        self.model = RecipeModel(recipe_id)

    def get_default_action(self):
        return 'Добро пожаловать в кулинарную книгу!'

    def get_recipes_auth(self, user_role=GUEST, available_roles=(IS_SUPERUSER, IS_STAFF, USER_OWNER)):
        access_check = check_access_role(user_role, available_roles)
        if not access_check:
            return 'Forbidden'
        if self.model.recipe_data:
            return self.model.recipe_data
        return None

    def get_all_recipes_names(self):
        names = []
        data = self.model.recipe_data
        if data:
            for item in data:
                names.append(item['name'])
            return names
        return None

    def get_all_authors(self):
        authors = []
        data = self.model.recipe_data
        if data:
            for item in data:
                if item['author'] not in authors:
                    authors.append(item['author'])
            return authors
        return None

    def get_all_cuisines(self):
        cuisines = []
        data = self.model.recipe_data
        if data:
            for item in data:
                if item['cuisine'] not in cuisines:
                    cuisines.append(item['cuisine'])
            return cuisines
        return None

    def get_recipe_by_name(self, name, user_role=GUEST, available_roles=(IS_SUPERUSER, IS_STAFF, USER_OWNER)):
        access_check = check_access_role(user_role, available_roles)
        if not access_check:
            return 'Forbidden'
        return self.model.get_recipe_by_name(name)

    def add_recipe(self, name, author, recipe_type, description, ingredients, cuisine, video_link=None,
                   user_role=GUEST, available_roles=(IS_STAFF,)):
        access_check = check_access_role(user_role, available_roles)
        if not access_check:
            return 'Forbidden'

        if not isinstance(name, str) or not name.strip():
            return False
        if not isinstance(author, str) or not author.strip():
            return False
        if not isinstance(recipe_type, str) or not recipe_type.strip():
            return False
        if not isinstance(description, str) or not description.strip():
            return False
        if not isinstance(ingredients, list) or len(ingredients) == 0:
            return False
        if not isinstance(cuisine, str) or not cuisine.strip():
            return False

        self.model.add_recipe(name, author, recipe_type, description, ingredients, cuisine, video_link)
        return True

    def get_recipe_statistics(self):
        data = self.model.recipe_data
        if not data:
            return None

        total = len(data)
        cuisines = {}
        recipe_types = {}
        authors = {}

        for recipe in data:
            cuisines[recipe['cuisine']] = cuisines.get(recipe['cuisine'], 0) + 1
            recipe_types[recipe['recipe_type']] = recipe_types.get(recipe['recipe_type'], 0) + 1
            authors[recipe['author']] = authors.get(recipe['author'], 0) + 1

        return {
            'total_recipes': total,
            'cuisines': cuisines,
            'recipe_types': recipe_types,
            'authors': authors
        }



