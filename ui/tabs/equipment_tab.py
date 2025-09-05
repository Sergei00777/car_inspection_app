from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QScrollArea,
                             QGroupBox, QCheckBox, QGridLayout)
from PyQt5.QtCore import Qt
from core.models import current_inspection


class EquipmentTab(QWidget):
    def __init__(self):
        super().__init__()
        self.equipment_data = current_inspection.equipment_data
        self.checkboxes = {}
        self.init_ui()
        self.load_data()

    def init_ui(self):
        main_layout = QVBoxLayout(self)

        # Создаем scroll area для прокрутки длинного списка
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_widget = QWidget()
        scroll_layout = QVBoxLayout(scroll_widget)

        # Группа "Климат и кондиционер"
        climate_group = QGroupBox("Климат и кондиционер")
        climate_layout = QHBoxLayout()

        self.checkboxes['climate_control'] = QCheckBox("Климат-контроль")
        self.checkboxes['air_conditioning'] = QCheckBox("Кондиционер")

        climate_layout.addWidget(self.checkboxes['climate_control'])
        climate_layout.addWidget(self.checkboxes['air_conditioning'])
        climate_group.setLayout(climate_layout)
        scroll_layout.addWidget(climate_group)

        # Группа "Оптика"
        optics_group = QGroupBox("Оптика")
        optics_layout = QGridLayout()

        self.checkboxes['xenon_lights'] = QCheckBox("Ксенон")
        self.checkboxes['headlight_washers'] = QCheckBox("Фарсомыватели")
        self.checkboxes['fog_lights'] = QCheckBox("ПТФ")
        self.checkboxes['mirror_heating'] = QCheckBox("Обогрев зеркал")
        self.checkboxes['windshield_heating'] = QCheckBox("Обогрев ветрового стекла")
        self.checkboxes['steering_wheel_heating'] = QCheckBox("Обогрев руля")

        optics_layout.addWidget(self.checkboxes['xenon_lights'], 0, 0)
        optics_layout.addWidget(self.checkboxes['headlight_washers'], 0, 1)
        optics_layout.addWidget(self.checkboxes['fog_lights'], 0, 2)
        optics_layout.addWidget(self.checkboxes['mirror_heating'], 1, 0)
        optics_layout.addWidget(self.checkboxes['windshield_heating'], 1, 1)
        optics_layout.addWidget(self.checkboxes['steering_wheel_heating'], 1, 2)

        optics_group.setLayout(optics_layout)
        scroll_layout.addWidget(optics_group)

        # Группа "Зеркала"
        mirrors_group = QGroupBox("Зеркала")
        mirrors_layout = QHBoxLayout()

        self.checkboxes['mirror_electric_adjust'] = QCheckBox("Электропривод зеркал")
        self.checkboxes['mirror_electric_folding'] = QCheckBox("Электроскладывание зеркал")

        mirrors_layout.addWidget(self.checkboxes['mirror_electric_adjust'])
        mirrors_layout.addWidget(self.checkboxes['mirror_electric_folding'])
        mirrors_group.setLayout(mirrors_layout)
        scroll_layout.addWidget(mirrors_group)

        # Группа "Защита"
        protection_group = QGroupBox("Защита")
        protection_layout = QHBoxLayout()

        self.checkboxes['bumper_grille'] = QCheckBox("Сетка в бампер")
        self.checkboxes['engine_guard'] = QCheckBox("Защита картера двигателя")

        protection_layout.addWidget(self.checkboxes['bumper_grille'])
        protection_layout.addWidget(self.checkboxes['engine_guard'])
        protection_group.setLayout(protection_layout)
        scroll_layout.addWidget(protection_group)

        # Группа "Замки и безопасность"
        security_group = QGroupBox("Замки и безопасность")
        security_layout = QGridLayout()

        self.checkboxes['central_locking'] = QCheckBox("Центральный замок")
        self.checkboxes['parktronic_front'] = QCheckBox("Парктроник передний")
        self.checkboxes['parktronic_rear'] = QCheckBox("Парктроник задний")
        self.checkboxes['rear_view_camera'] = QCheckBox("Камера заднего вида")

        security_layout.addWidget(self.checkboxes['central_locking'], 0, 0)
        security_layout.addWidget(self.checkboxes['parktronic_front'], 0, 1)
        security_layout.addWidget(self.checkboxes['parktronic_rear'], 0, 2)
        security_layout.addWidget(self.checkboxes['rear_view_camera'], 1, 0)

        security_group.setLayout(security_layout)
        scroll_layout.addWidget(security_group)

        # Группа "Внешние элементы"
        exterior_group = QGroupBox("Внешние элементы")
        exterior_layout = QGridLayout()

        self.checkboxes['roof_rails'] = QCheckBox("Рейлинги на крыше")
        self.checkboxes['sunroof'] = QCheckBox("Люк")
        self.checkboxes['panoramic_roof'] = QCheckBox("Панорамная крыша")
        self.checkboxes['roof_rack'] = QCheckBox("Багажник на крыше")
        self.checkboxes['alloy_wheels'] = QCheckBox("Литые диски")
        self.checkboxes['wheel_caps'] = QCheckBox("Колпаки колес декоративные")
        self.checkboxes['wheel_locks'] = QCheckBox("Секретки на колесах")
        self.checkboxes['window_tinting'] = QCheckBox("Тонировка стекол")

        exterior_layout.addWidget(self.checkboxes['roof_rails'], 0, 0)
        exterior_layout.addWidget(self.checkboxes['sunroof'], 0, 1)
        exterior_layout.addWidget(self.checkboxes['panoramic_roof'], 0, 2)
        exterior_layout.addWidget(self.checkboxes['roof_rack'], 1, 0)
        exterior_layout.addWidget(self.checkboxes['alloy_wheels'], 1, 1)
        exterior_layout.addWidget(self.checkboxes['wheel_caps'], 1, 2)
        exterior_layout.addWidget(self.checkboxes['wheel_locks'], 2, 0)
        exterior_layout.addWidget(self.checkboxes['window_tinting'], 2, 1)

        exterior_group.setLayout(exterior_layout)
        scroll_layout.addWidget(exterior_group)

        # Группа "Салон"
        interior_group = QGroupBox("Салон")
        interior_layout = QGridLayout()

        self.checkboxes['leather_interior'] = QCheckBox("Кожаный салон")
        self.checkboxes['combined_interior'] = QCheckBox("Комбинированный салон")
        self.checkboxes['fabric_interior'] = QCheckBox("Тканевый салон")
        self.checkboxes['seat_heating_front'] = QCheckBox("Подогрев передних сидений")
        self.checkboxes['seat_heating_rear'] = QCheckBox("Подогрев задних сидений")
        self.checkboxes['seat_electric_adjust'] = QCheckBox("Электропривод сидений")
        self.checkboxes['seat_ventilation'] = QCheckBox("Вентиляция сидений")
        self.checkboxes['seat_memory'] = QCheckBox("Память сидений")
        self.checkboxes['adjustable_steering'] = QCheckBox("Регулируемая рулевая колонка")
        self.checkboxes['multifunction_steering'] = QCheckBox("Мультируль")
        self.checkboxes['power_steering'] = QCheckBox("Усилитель руля")
        self.checkboxes['electric_windows'] = QCheckBox("Электростеклоподъемники")

        interior_layout.addWidget(self.checkboxes['leather_interior'], 0, 0)
        interior_layout.addWidget(self.checkboxes['combined_interior'], 0, 1)
        interior_layout.addWidget(self.checkboxes['fabric_interior'], 0, 2)
        interior_layout.addWidget(self.checkboxes['seat_heating_front'], 1, 0)
        interior_layout.addWidget(self.checkboxes['seat_heating_rear'], 1, 1)
        interior_layout.addWidget(self.checkboxes['seat_electric_adjust'], 1, 2)
        interior_layout.addWidget(self.checkboxes['seat_ventilation'], 2, 0)
        interior_layout.addWidget(self.checkboxes['seat_memory'], 2, 1)
        interior_layout.addWidget(self.checkboxes['adjustable_steering'], 2, 2)
        interior_layout.addWidget(self.checkboxes['multifunction_steering'], 3, 0)
        interior_layout.addWidget(self.checkboxes['power_steering'], 3, 1)
        interior_layout.addWidget(self.checkboxes['electric_windows'], 3, 2)

        interior_group.setLayout(interior_layout)
        scroll_layout.addWidget(interior_group)

        # Группа "Ковры"
        mats_group = QGroupBox("Ковры")
        mats_layout = QHBoxLayout()

        self.checkboxes['rubber_mats'] = QCheckBox("Ковры резиновые")
        self.checkboxes['velour_mats'] = QCheckBox("Ковры велюровые")

        mats_layout.addWidget(self.checkboxes['rubber_mats'])
        mats_layout.addWidget(self.checkboxes['velour_mats'])
        mats_group.setLayout(mats_layout)
        scroll_layout.addWidget(mats_group)

        # Группа "Мультимедиа"
        media_group = QGroupBox("Мультимедиа")
        media_layout = QGridLayout()

        self.checkboxes['audio_player'] = QCheckBox("ОУ/МРЗ-проигрыватель")
        self.checkboxes['multimedia_system'] = QCheckBox("Мультимедийная система")
        self.checkboxes['navigation'] = QCheckBox("Навигация")
        self.checkboxes['dvd'] = QCheckBox("DVD")
        self.checkboxes['tv'] = QCheckBox("TV")
        self.checkboxes['ceiling_monitor'] = QCheckBox("Монитор потолочный")
        self.checkboxes['headrest_monitors'] = QCheckBox("Монитор в подголовниках")
        self.checkboxes['bluetooth'] = QCheckBox("Bluetooth")

        media_layout.addWidget(self.checkboxes['audio_player'], 0, 0)
        media_layout.addWidget(self.checkboxes['multimedia_system'], 0, 1)
        media_layout.addWidget(self.checkboxes['navigation'], 0, 2)
        media_layout.addWidget(self.checkboxes['dvd'], 1, 0)
        media_layout.addWidget(self.checkboxes['tv'], 1, 1)
        media_layout.addWidget(self.checkboxes['ceiling_monitor'], 1, 2)
        media_layout.addWidget(self.checkboxes['headrest_monitors'], 2, 0)
        media_layout.addWidget(self.checkboxes['bluetooth'], 2, 1)

        media_group.setLayout(media_layout)
        scroll_layout.addWidget(media_group)

        # Группа "Датчики и системы"
        sensors_group = QGroupBox("Датчики и системы")
        sensors_layout = QGridLayout()

        self.checkboxes['light_sensor'] = QCheckBox("Датчик света")
        self.checkboxes['rain_sensor'] = QCheckBox("Датчик дождя")
        self.checkboxes['cruise_control'] = QCheckBox("Круиз-контроль")

        sensors_layout.addWidget(self.checkboxes['light_sensor'], 0, 0)
        sensors_layout.addWidget(self.checkboxes['rain_sensor'], 0, 1)
        sensors_layout.addWidget(self.checkboxes['cruise_control'], 0, 2)

        sensors_group.setLayout(sensors_layout)
        scroll_layout.addWidget(sensors_group)

        # Группа "Безопасность"
        safety_group = QGroupBox("Безопасность")
        safety_layout = QGridLayout()

        self.checkboxes['airbag_front'] = QCheckBox("Air-bag (передние)")
        self.checkboxes['airbag_side'] = QCheckBox("Air-bag (боковые)")
        self.checkboxes['abs'] = QCheckBox("ABS")
        self.checkboxes['traction_control'] = QCheckBox("Антипробуксовочная система")
        self.checkboxes['esp'] = QCheckBox("Система курсовой устойчивости")
        self.checkboxes['preheater'] = QCheckBox("Предпусковой подогреватель")
        self.checkboxes['immobilizer'] = QCheckBox("Иммобилайзер")
        self.checkboxes['hood_lock'] = QCheckBox("Замок капота")
        self.checkboxes['gearbox_lock'] = QCheckBox("Замок КПП")
        self.checkboxes['satellite_alarm'] = QCheckBox("Спутниковая охранная система")
        self.checkboxes['alarm_system'] = QCheckBox("Сигнализация")

        safety_layout.addWidget(self.checkboxes['airbag_front'], 0, 0)
        safety_layout.addWidget(self.checkboxes['airbag_side'], 0, 1)
        safety_layout.addWidget(self.checkboxes['abs'], 0, 2)
        safety_layout.addWidget(self.checkboxes['traction_control'], 1, 0)
        safety_layout.addWidget(self.checkboxes['esp'], 1, 1)
        safety_layout.addWidget(self.checkboxes['preheater'], 1, 2)
        safety_layout.addWidget(self.checkboxes['immobilizer'], 2, 0)
        safety_layout.addWidget(self.checkboxes['hood_lock'], 2, 1)
        safety_layout.addWidget(self.checkboxes['gearbox_lock'], 2, 2)
        safety_layout.addWidget(self.checkboxes['satellite_alarm'], 3, 0)
        safety_layout.addWidget(self.checkboxes['alarm_system'], 3, 1)

        safety_group.setLayout(safety_layout)
        scroll_layout.addWidget(safety_group)

        # Группа "Документы и ключи"
        docs_group = QGroupBox("Документы и ключи")
        docs_layout = QGridLayout()

        self.checkboxes['service_book'] = QCheckBox("Сервисная книга")
        self.checkboxes['user_manual'] = QCheckBox("Руководство по эксплуатации")
        self.checkboxes['second_key_set'] = QCheckBox("Второй комплект ключей")

        docs_layout.addWidget(self.checkboxes['service_book'], 0, 0)
        docs_layout.addWidget(self.checkboxes['user_manual'], 0, 1)
        docs_layout.addWidget(self.checkboxes['second_key_set'], 0, 2)

        docs_group.setLayout(docs_layout)
        scroll_layout.addWidget(docs_group)

        # Добавляем отступ внизу
        scroll_layout.addStretch()

        scroll_area.setWidget(scroll_widget)
        main_layout.addWidget(scroll_area)

        # Подключаем сигналы
        self.connect_signals()

    def connect_signals(self):
        """Подключение сигналов всех чекбоксов"""
        for checkbox in self.checkboxes.values():
            checkbox.stateChanged.connect(self.save_data)

    def load_data(self):
        """Загрузка данных из модели в чекбоксы"""
        for attr_name, checkbox in self.checkboxes.items():
            value = getattr(self.equipment_data, attr_name, False)
            checkbox.setChecked(value)

    def save_data(self):
        """Сохранение данных из чекбоксов в модель"""
        for attr_name, checkbox in self.checkboxes.items():
            setattr(self.equipment_data, attr_name, checkbox.isChecked())