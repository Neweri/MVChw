class ShoeView:

    def __init__(self, controller):
        self.controller = controller

    def display_default_action(self):
        print(f'{self.controller.get_default_action()}')

    def display_shoe_info(self, user_role='guest'):
        result = self.controller.get_shoe_info(user_role)
        if result == 'Forbidden':
            print(result)
        elif result:
            print(f'\n Информация об обуви:')
            for key, value in result.items():
                print(f'  {key}: {value}')
        else:
            print(f'Нет данных об обуви')

    def display_shoe_type(self):
        result = self.controller.get_shoe_type()
        if result:
            print(f'Тип обуви: {result}')
        else:
            print(f'Тип обуви не указан')

    def display_price(self):
        result = self.controller.get_price()
        if result:
            print(f'Цена: {result} руб.')
        else:
            print(f'Цена не указана')

    def display_size(self):
        result = self.controller.get_size()
        if result:
            print(f'Размер: {result}')
        else:
            print(f'Размер не указан')

    def display_add_shoe(self, shoe_type, kind, color, price, manufacturer, size, user_role='guest'):
        if shoe_type not in ['мужская', 'женская']:
            print(f'Ошибка: тип должен быть "мужская" или "женская"')
        elif not isinstance(price, (int, float)) or price <= 0:
            print(f'Ошибка: цена должна быть положительным числом')
        elif not isinstance(size, int) or size <= 0:
            print(f'Ошибка: размер должен быть положительным целым числом')
        else:
            result = self.controller.add_shoe(shoe_type, kind, color, price, manufacturer, size, user_role)
            if result is False:
                print(f'Ошибка при добавлении обуви')
            elif result == 'Forbidden':
                print(result)
            else:
                print(f'Обувь успешно добавлена: {shoe_type}, {kind}, {color}, {price}₽, {manufacturer}, {size}р')

    def display_update_shoe(self, user_role='guest', **kwargs):
        if not kwargs:
            print('Нет данных для обновления')
            return

        result = self.controller.update_shoe(user_role, **kwargs)
        if result is False:
            print(f'Ошибка при обновлении данных')
        elif result == 'Forbidden':
            print(result)
        else:
            print(f'Данные обуви успешно обновлены')
