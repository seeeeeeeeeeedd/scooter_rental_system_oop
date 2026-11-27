from transport_service import TransportService
from electric_bicycle import ElectricBicycle
from electric_scooter import ElectricScooter
from transport import Transport

UNKNOWN_COMMAND_MESSAGE = 'Неизвестная команда. Попробуйте снова'

commands = {
    '1': 'Добавить транспорт',
    '2': 'Показать весь транспорт',
    '3': 'Рассчитать стоимость поездки',
    '4': 'Изменить техническое состояние',
    '5': 'Выйти из программы'
}

(ADD_TRANSPORT_COMMAND, SHOW_TRANSPORT_COMMAND,
 CALCULATE_COST_COMMAND, CHANGE_STATUS_COMMAND, EXIT_COMMAND) = commands.keys()

TRANSPORT_TYPES_TITLES = {
    '1': 'Электросамокат',
    '2': 'Электровелосипед'
}

SCOOTER_TYPE, BICYCLE_TYPE = TRANSPORT_TYPES_TITLES.keys()

service = TransportService()


def print_commands() -> None:
    for number, command in commands.items():
        print(f'{number}: {command}')


def print_transport_types() -> None:
    for number, title in TRANSPORT_TYPES_TITLES.items():
        print(f'{number}: {title}')


def print_technical_statuses() -> None:
    for number, title in Transport.TECHNICAL_STATUSES.items():
        print(f'{number}: {title}')


def input_valid_number(prompt: str) -> int:
    while True:
        user_input = input(prompt).strip()

        try:
            user_input = int(user_input)

            return user_input
        except ValueError:
            print('Значение должно быть числом')


def add_transport() -> None:
    print_transport_types()
    user_transport_number = input('Укажите номер выбранного типа транспорта: ').strip()

    if user_transport_number == SCOOTER_TYPE:
        transport = ElectricScooter
    elif user_transport_number == BICYCLE_TYPE:
        transport = ElectricBicycle
    else:
        print(UNKNOWN_COMMAND_MESSAGE)

        return

    current_transport = transport

    user_transport_id = input_valid_number('Укажите id транспорта: ')
    print_technical_statuses()

    user_transport_status_number = input('Укажите номер технического состояния транспорта: ').strip()

    if user_transport_status_number not in Transport.TECHNICAL_STATUSES:
        print(UNKNOWN_COMMAND_MESSAGE)

        return

    user_status_title = Transport.TECHNICAL_STATUSES[user_transport_status_number]

    current_transport = current_transport(user_transport_id, user_status_title)

    if service.add_transport(current_transport):
        print('Транспорт успешно добавлен')
    else:
        print('Транспорт с таким id уже существует')


def show_transport() -> None:
    all_transport = service.get_transport()

    if not all_transport:
        print('Список пуст')

        return

    for transport_id, transport in all_transport.items():
        transport_title = transport.get_type_title()
        transport_technical_status = transport.get_technical_status()
        transport_rate = transport.get_rate()
        print(f'{transport_id}: {transport_title}, {transport_technical_status}, тариф: {transport_rate}')


def calculate_ride_cost() -> None:
    show_transport()

    user_transport_id = input_valid_number('Укажите id транспорта: ')
    user_ride_time = input_valid_number('Укажите время поездки в минутах: ')
    user_mileage = input_valid_number('Укажите пробег в километрах: ')

    try:
        ride_cost = service.calculate_transport_ride_cost(user_transport_id, user_ride_time, user_mileage)
        print(f'Стоимость поездки: {ride_cost}')
    except KeyError:
        print('Транспорт с таким id не найден')


def change_status() -> None:
    show_transport()

    user_transport_id = input_valid_number('Укажите id транспорта: ')

    print_technical_statuses()
    status_number = input('Укажите номер нового технического состояния: ').strip()

    if status_number not in Transport.TECHNICAL_STATUSES:
        print(UNKNOWN_COMMAND_MESSAGE)

        return

    new_status = Transport.TECHNICAL_STATUSES[status_number]

    try:
        service.change_transport_status(user_transport_id, new_status)
        print('Техническое состояние изменено')
    except KeyError:
        print('Транспорт с таким id не найден')


is_program_running = True

while is_program_running:
    print_commands()
    user_command_number = input('Выберите действие и укажите его номер: ').strip()

    if user_command_number in commands:
        if user_command_number == ADD_TRANSPORT_COMMAND:
            add_transport()
        elif user_command_number == SHOW_TRANSPORT_COMMAND:
            show_transport()
        elif user_command_number == CALCULATE_COST_COMMAND:
            calculate_ride_cost()
        elif user_command_number == CHANGE_STATUS_COMMAND:
            change_status()
        elif user_command_number == EXIT_COMMAND:
            print('Выход из программы')
            is_program_running = False
    else:
        print(UNKNOWN_COMMAND_MESSAGE)
