from shoes_controller import ShoesController, ShoeModel, ShoesView



if __name__ == '__main__':
    shoe_controller = ShoesController('shoe_001')
    shoe_controller2 = ShoesController('shoe_002')

    shoe_view = ShoesView(shoe_controller)
    shoe_view2 = ShoesView(shoe_controller2)

    print("\nДобавление обуви")
    shoe_view.display_add_shoe('мужская', 'кроссовки', 'черный', 4999, 'Nike', 42, 'is_staff')
    shoe_view.display_add_shoe('женская', 'сапоги', 'коричневый', 7500, 'ECCO', 37, 'is_staff')

    shoe_view2.display_add_shoe('мужская', 'сандалии', 'красный', 2000, 'Adidas', 30, 'is_staff')
    shoe_view2.display_add_shoe('женская', 'туфли', 'черный', 500, 'Clarks', 43, 'is_staff')
    print("\nИнформация об обуви")
    shoe_view.display_default_action()
    print("\nОбщая информация")
    shoe_view.display_shoe_info('user_owner')
    shoe_view2.display_shoe_info('user_owner')

    ShoeModel.save_all_shoes_data()
    print("\nВсе данные сохранены в JSON файлы")