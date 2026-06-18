import json

class RecipeModel:
    all_recipes = []

    def __init__(self, recipes_id):
        self.__recipes_id = recipes_id
        self.__recipe_data = []
        RecipeModel.all_recipes.append({recipes_id: self.__recipe_data})

    @property
    def recipes_id(self):
        return self.__recipes_id

    @property
    def recipe_data(self):
        return self.__recipe_data

    def add_recipe(self, name, author, recipe_type, description, ingredients, cuisine, video_link=None):
        data = {
            'name': name,
            'author': author,
            'recipe_type': recipe_type,
            'description': description,
            'ingredients': ingredients,
            'cuisine': cuisine,
            'video_link': video_link,
        }
        self.recipe_data.append(data)

    def clear_data(self):
        self.recipe_data.clear()

    def update_json(self):
        try:
            with open(rf'recipes_data\{self.__recipes_id}.json', 'r', encoding='utf-8') as file:
                data = json.load(file)
            print(data)
            self.recipe_data.append(data)
        except Exception as ex:
            print(ex)
        with open(rf'recipes_data\{self.__recipes_id}.json', 'w', encoding='utf-8') as file:
            json.dump(self.recipe_data, file, ensure_ascii=False, indent=4)

    @classmethod
    def save_all_recipes_data(cls):
        with open(rf'recipes_data/all_recipes_data.json', 'w', encoding='utf-8') as file:
            json.dump(cls.all_recipes, file, ensure_ascii=False, indent=4)

    def get_recipe_by_name(self, name):
        for recipe in self.recipe_data:
            if recipe['name'].lower() == name.lower():
                return recipe
        return None

    def get_recipes_by_author(self, author):
        return [recipe for recipe in self.recipe_data if recipe['author'].lower() == author.lower()]

    def get_recipes_by_cuisine(self, cuisine):
        return [recipe for recipe in self.recipe_data if recipe['cuisine'].lower() == cuisine.lower()]

    def get_recipes_by_type(self, recipe_type):
        return [recipe for recipe in self.recipe_data if recipe['recipe_type'].lower() == recipe_type.lower()]

    def get_recipes_by_ingredient(self, ingredient):
        result = []
        for recipe in self.recipe_data:
            ingredients_lower = [i.lower() for i in recipe['ingredients']]
            if ingredient.lower() in ingredients_lower:
                result.append(recipe)
        return result

