from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QGroupBox,
                             QRadioButton, QButtonGroup, QLabel, QGridLayout)
from PyQt5.QtCore import Qt
from core.models import current_inspection


class TestDriveTab(QWidget):
    def __init__(self):
        super().__init__()
        self.test_drive_data = current_inspection.test_drive_data
        self.radio_groups = {}
        self.init_ui()
        self.load_data()

    def init_ui(self):
        layout = QVBoxLayout(self)

        # Группа "Проверка при тест-драйве"
        during_drive_group = QGroupBox("ПРОВЕРКА ПРИ ТЕСТ-ДРАЙВЕ")
        during_layout = QGridLayout()

        # Заголовки
        during_layout.addWidget(QLabel("Параметр"), 0, 0)
        during_layout.addWidget(QLabel("Норма"), 0, 1)
        during_layout.addWidget(QLabel("Не норма"), 0, 2)

        # Список проверок при тест-драйве
        during_checks = [
            ("Посторонний шум в моторном отсеке", "engine_noise"),
            ("Работа КПП", "transmission_work"),
            ("Работа навигационной системы", "navigation_work"),
            ("Работа усилителя руля", "power_steering_work"),
            ("Увод в сторону от прямолинейного движения", "pull_to_side"),
            ("Увод в сторону при торможении", "brake_pull"),
            ("Биение тормозных дисков", "brake_vibration"),
            ("Стуки/посторонние шумы при движении", "driving_noise"),
            ("Работа сцепления", "clutch_work")
        ]

        for row, (label_text, attr_name) in enumerate(during_checks, 1):
            during_layout.addWidget(QLabel(label_text), row, 0)

            yes_radio = QRadioButton("Да")
            no_radio = QRadioButton("Нет")

            button_group = QButtonGroup(self)
            button_group.addButton(yes_radio)
            button_group.addButton(no_radio)
            button_group.setObjectName(attr_name)

            during_layout.addWidget(yes_radio, row, 1)
            during_layout.addWidget(no_radio, row, 2)

            self.radio_groups[attr_name] = button_group

        during_drive_group.setLayout(during_layout)
        layout.addWidget(during_drive_group)

        # Группа "Проверка после тест-драйва"
        after_drive_group = QGroupBox("ПРОВЕРКА ПОСЛЕ ТЕСТ-ДРАЙВА")
        after_layout = QGridLayout()

        # Заголовки
        after_layout.addWidget(QLabel("Параметр"), 0, 0)
        after_layout.addWidget(QLabel("Норма"), 0, 1)
        after_layout.addWidget(QLabel("Не норма"), 0, 2)

        # Список проверок после тест-драйва
        after_checks = [
            ("Работа доп. оборудования (CD, DVD, парктр. и т.д.)", "additional_equipment_work"),
            ("Проверка кол-ва рабочих ключей", "keys_check"),
            ("Наличие кузовных ремонтов", "body_repairs"),
            ("Работа стеклоподъемников, электропривод зеркал", "windows_mirrors_work"),
            ("Работа механизмов регулировки сидений, рулевой колонки", "seats_steering_adjust"),
            ("Возможность раскладывания задних сидений", "rear_seats_fold"),
            ("Работа ремней безопасности, возвратных катушек", "seatbelts_work")
        ]

        for row, (label_text, attr_name) in enumerate(after_checks, 1):
            after_layout.addWidget(QLabel(label_text), row, 0)

            yes_radio = QRadioButton("Да")
            no_radio = QRadioButton("Нет")

            button_group = QButtonGroup(self)
            button_group.addButton(yes_radio)
            button_group.addButton(no_radio)
            button_group.setObjectName(attr_name)

            after_layout.addWidget(yes_radio, row, 1)
            after_layout.addWidget(no_radio, row, 2)

            self.radio_groups[attr_name] = button_group

        after_drive_group.setLayout(after_layout)
        layout.addWidget(after_drive_group)

        # Добавляем отступ
        layout.addStretch()

        # Подключаем сигналы
        self.connect_signals()

    def connect_signals(self):
        """Подключение сигналов всех радио-кнопок"""
        for button_group in self.radio_groups.values():
            button_group.buttonClicked.connect(self.save_data)

    def load_data(self):
        """Загрузка данных из модели в радио-кнопки"""
        for attr_name, button_group in self.radio_groups.items():
            value = getattr(self.test_drive_data, attr_name, False)
            # Находим кнопку "Да" (первая кнопка в группе)
            yes_button = button_group.buttons()[0]
            yes_button.setChecked(value)

    def save_data(self):
        """Сохранение данных из радио-кнопок в модель"""
        for attr_name, button_group in self.radio_groups.items():
            # Первая кнопка в группе - "Да", вторая - "Нет"
            buttons = button_group.buttons()
            if buttons:
                value = buttons[0].isChecked()
                setattr(self.test_drive_data, attr_name, value)