class RecipeView:
    def __init__(self, controller: RecipeController):
        self.controller = controller

    def display_default_action(self):
        print(f'{self.controller.get_default_action()}')

    def display_recipe_info(self, user_role='guest'):
        result = self.controller.get_recipes_auth(user_role)
        if result == 'Forbidden':
            print(result)
        elif result:
            print(f'\nИнформация о рецептах')
            for item in result:
                print(f'\nНазвание: {item["name"]}')
                print(f'Автор: {item["author"]}')
                print(f'Тип: {item["recipe_type"]}')
                print(f'Кухня: {item["cuisine"]}')
                print(f'Описание: {item["description"]}')
                print(f'Ингредиенты: {", ".join(item["ingredients"])}')
                if item.get('video_link'):
                    print(f'Видео: {item["video_link"]}')
        else:
            print('Нет данных о рецептах')

    def display_recipe_names(self):
        result = self.controller.get_all_recipes_names()
        if result:
            print('\nСписок рецептов:')
            for i, name in enumerate(result, 1):
                print(f'{i}. {name}')
        else:
            print('Нет рецептов')

    def display_authors(self):
        result = self.controller.get_all_authors()
        if result:
            print('\nАвторы рецептов:')
            for author in result:
                print(f'• {author}')
        else:
            print('Нет авторов')

    def display_cuisines(self):
        result = self.controller.get_all_cuisines()
        if result:
            print('\nКухни:')
            for cuisine in result:
                print(f'• {cuisine}')
        else:
            print('Нет информации о кухнях')

    def display_recipe_by_name(self, name, user_role='guest'):
        result = self.controller.get_recipe_by_name(name, user_role)
        if result == 'Forbidden':
            print(result)
        elif result:
            print(f'\nРецепт "{name}":')
            print(f'Автор: {result["author"]}')
            print(f'Тип: {result["recipe_type"]}')
            print(f'Кухня: {result["cuisine"]}')
            print(f'Описание: {result["description"]}')
            print(f'Ингредиенты: {", ".join(result["ingredients"])}')
            if result.get('video_link'):
                print(f'Видео: {result["video_link"]}')
        else:
            print(f'Рецепт "{name}" не найден')


    def display_add_recipe(self, name, author, recipe_type, description, ingredients, cuisine, video_link=None,
                           user_role='is_staff'):
        if not name or not isinstance(name, str):
            print('Ошибка: название рецепта обязательно')
            return
        if not author or not isinstance(author, str):
            print('Ошибка: автор обязателен')
            return
        if not recipe_type or not isinstance(recipe_type, str):
            print('Ошибка: тип рецепта обязателен')
            return
        if not description or not isinstance(description, str):
            print('Ошибка: описание обязательно')
            return
        if not ingredients or not isinstance(ingredients, list) or len(ingredients) == 0:
            print('Ошибка: добавьте хотя бы один ингредиент')
            return
        if not cuisine or not isinstance(cuisine, str):
            print('Ошибка: кухня обязательна')
            return

        result = self.controller.add_recipe(name, author, recipe_type, description, ingredients, cuisine, video_link,
                                            user_role)
        if result is False:
            print('Ошибка ввода данных')
        elif result == 'Forbidden':
            print(result)
        else:
            print(f'Рецепт успешно добавлен: "{name}" от {author}')

    def display_statistics(self, user_role='guest'):
        result = self.controller.get_recipe_statistics()
        if not result:
            print('Нет данных для статистики')
            return

        print('\nСтатистика рецептов:')
        print(f'Всего рецептов: {result["total_recipes"]}')

        print('\nПо кухням:')
        for cuisine, count in result['cuisines'].items():
            print(f'{cuisine}: {count}')

        print('\nПо типам:')
        for recipe_type, count in result['recipe_types'].items():
            print(f'{recipe_type}: {count}')

        print('\nПо авторам:')
        for author, count in result['authors'].items():
            print(f'{author}: {count}')