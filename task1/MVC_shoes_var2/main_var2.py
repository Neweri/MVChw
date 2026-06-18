from shoe_controller import ShoeController, ShoeModel, ShoeView





if __name__ == '__main__':
    shoe_controller = ShoeController('shoe_001')
    shoe_controller2 =  ShoeController('shoe_002')


    shoe_view = ShoeView(shoe_controller)
    shoe_view2 = ShoeView(shoe_controller2)


    print("\nДобавление обуви")
    shoe_view.display_add_shoe('мужская', 'кроссовки', 'черный', 4999.99, 'Nike', 42, 'is_staff')
    shoe_view.display_add_shoe('женская', 'сапоги', 'коричневый', -500.00, 'ECCO', 37, 'is_staff')

    shoe_view2.display_add_shoe('детская', 'сандалии', 'красный', 2000, 'Adidas', 30, 'is_staff')
    shoe_view2.display_add_shoe('женская', 'туфли', 'черный', 2500, 'Clarks', 43, 'is_staff')

    print("\nИнформация об обуви")
    shoe_view.display_default_action()
    shoe_view.display_shoe_info('user_owner')
    print()
    shoe_view.display_shoe_type()
    shoe_view.display_price()
    shoe_view.display_size()

    print("\nОбновление данных")
    shoe_view.display_update_shoe('is_staff', price=5500.00, color='белый')

    print("\nОбновленная информация")
    shoe_view.display_shoe_info('user_owner')

    print("\nУдаление данных (недостаточно прав)")
    result = shoe_controller.delete_shoe_data('is_staff')
    print(f"Результат: {result}")

    ShoeModel.save_all_shoes_data()
    print("\n Все данные сохранены в JSON файлы")