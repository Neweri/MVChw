

class ShoesView:
    def __init__(self, controller: ShoesController):
        self.controller = controller

    def display_default_action(self):
        print(f'{self.controller.get_default_action()}')

    def display_shoe_info(self, user_role='guest'):
        result = self.controller.get_shoes_auth(user_role)
        if result == 'Forbidden':
            print(result)
        elif result:
            print(f'\n Информация об обуви:')
            for item in result:
                print(f'{item['manufacturer']}, {item['color']}, {item['kind']}, {item['shoe_type']}, {item['size']}: {item['price']}P')
        else:
            print(f'Нет данных об обуви')

    def display_shoe_type(self):
        result = self.controller.get_shoe_type()
        if result:
            for i in result:
                print(f'Тип обуви: {i}')
        else:
            print(f'Тип обуви не указан')

    def display_price(self):
        result = self.controller.get_price()
        if result:
            for i in result:
                print(f'Цена: {i} руб.')
        else:
            print(f'Цена не указана')

    def display_size(self):
        result = self.controller.get_size()
        if result:
            print(f'Размер: {result}')
        else:
            print(f'Размер не указан')

    def display_all_data_list(self, user_role='guest'):
        result = self.controller.get_all_data_list(user_role)
        if result:
            print(result)
        else:
            print("Нет данных.")

    def display_add_shoe(self, shoe_type, kind, color, price, manufacturer, size, user_role):
        if not isinstance(price, int):
            print('Неверный тип данных')
        if not isinstance(size, int):
            print('Неверный тип данных')
        elif not 0 < price:
            print('Неверный числовой диапазон')
        elif not 32 < size or size > 44:
            print('Неверный числовой диапазон')
        else:
            result = self.controller.add_shoe(shoe_type, price,size, kind, color, manufacturer, user_role)
            if result is False:
                print('Ошибка ввода')
            elif result == 'Forbidden':
                print(result)
            else:
                print(f'Обувь успешно добавлена: {manufacturer}, {kind}, {color}, {shoe_type}')

