from recip_controller import RecipeController, RecipeModel, RecipeView



if __name__ == '__main__':
    recipe_controller1 = RecipeController('recipes_001')
    recipe_controller2 = RecipeController('recipes_002')

    recipe_view1 = RecipeView(recipe_controller1)
    recipe_view2 = RecipeView(recipe_controller2)

    recipe_view1.display_add_recipe(
        'Борщ украинский',
        'Ольга Франко',
        'Первое блюдо',
        'Традиционный украинский борщ с пампушками',
        ['свекла', 'капуста', 'морковь', 'лук', 'картофель', 'томатная паста', 'чеснок', 'свинина', 'сметана'],
        'Украинская',
        'https://www.youtube.com/shorts/GsbV2RyY5s4',
        'is_staff'
    )

    recipe_view1.display_add_recipe(
        'Паста карбонара',
        'Мария Росси',
        'Второе блюдо',
        'Классическая итальянская паста с яйцом, пармезаном и беконом',
        ['спагетти', 'яйца', 'пармезан', 'бекон', 'чеснок', 'оливковое масло', 'соль', 'перец'],
        'Итальянская',
        'https://www.youtube.com/shorts/ZdEonvYl0pM',
        'is_staff'
    )

    recipe_view2.display_add_recipe(
        'Салат Цезарь',
        'Джон Смит',
        'Закуска',
        'Знаменитый салат с курицей, сухариками и соусом Цезарь',
        ['куриное филе', 'салат романо', 'сухарики', 'пармезан', 'яйцо', 'чеснок', 'лимон', 'оливковое масло'],
        'Американская',
        'https://www.youtube.com/shorts/b4D4zaoiMaU',
        'is_staff'
    )

    recipe_view2.display_add_recipe(
        'Клубничный чизкейк',
        'София Винтер',
        'Десерт',
        'Нежный творожный десерт с клубничным топпингом',
        ['творожный сыр', 'печенье', 'сливки', 'сахар', 'яйца', 'клубника', 'лимонный сок'],
        'Американская',
        'https://www.youtube.com/shorts/nVEqE145Mrc',
        'is_staff'
    )

    recipe_view1.display_default_action()
    recipe_view1.display_recipe_info('user_owner')
    recipe_view2.display_recipe_info('user_owner')

    recipe_view1.display_recipe_names()
    recipe_view2.display_recipe_names()
    recipe_view1.display_cuisines()
    recipe_view2.display_authors()

    recipe_view1.display_recipe_by_name('Борщ украинский', 'user_owner')
    recipe_view2.display_recipe_by_name('Клубничный чизкейк', 'user_owner')

    recipe_view1.display_statistics('user_owner')
    recipe_view2.display_statistics('user_owner')

    RecipeModel.save_all_recipes_data()
    print("\nВсе данные сохранены в JSON файлы")
