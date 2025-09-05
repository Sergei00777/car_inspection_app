from PyQt5.QtWidgets import (QWidget, QFormLayout, QLineEdit, QComboBox,
                             QSpinBox, QCheckBox, QDateEdit, QGroupBox,
                             QVBoxLayout, QHBoxLayout)
from PyQt5.QtCore import Qt, QDate
from core.models import CarData, DriveType, TransmissionType, BodyType, FuelType
from core.models import current_inspection


class GeneralInfoTab(QWidget):
    def __init__(self):
        super().__init__()
        self.car_data = current_inspection.car_data
        self.init_ui()
        self.load_data()

    def init_ui(self):
        layout = QVBoxLayout(self)

        # Группа "Клиент"
        client_group = QGroupBox("1. Клиент")
        client_layout = QFormLayout()

        self.client_name_edit = QLineEdit()
        self.client_phone_edit = QLineEdit()
        self.additional_info_edit = QLineEdit()

        client_layout.addRow("ФИО/Наименование организации:", self.client_name_edit)
        client_layout.addRow("Контактный телефон:", self.client_phone_edit)
        client_layout.addRow("Дополнительно:", self.additional_info_edit)

        client_group.setLayout(client_layout)
        layout.addWidget(client_group)

        # Группа "Автомобиль клиента"
        car_group = QGroupBox("2. Автомобиль клиента")
        car_layout = QFormLayout()

        # Первая строка
        row1_layout = QHBoxLayout()
        self.brand_edit = QLineEdit()
        self.model_edit = QLineEdit()
        self.year_spin = QSpinBox()
        self.year_spin.setRange(1900, 2100)
        self.year_spin.setValue(2024)
        self.color_edit = QLineEdit()

        row1_layout.addWidget(self.brand_edit)
        row1_layout.addWidget(self.model_edit)
        row1_layout.addWidget(self.year_spin)
        row1_layout.addWidget(self.color_edit)

        car_layout.addRow("Марка - Модель - Год выпуска - Цвет:", row1_layout)

        # Вторая строка
        row2_layout = QHBoxLayout()
        self.on_warranty_check = QCheckBox("На гарантии")
        self.drive_type_combo = QComboBox()
        self.drive_type_combo.addItems([drive.value for drive in DriveType])
        self.transmission_combo = QComboBox()
        self.transmission_combo.addItems([trans.value for trans in TransmissionType])
        self.body_type_combo = QComboBox()
        self.body_type_combo.addItems([body.value for body in BodyType])

        row2_layout.addWidget(self.on_warranty_check)
        row2_layout.addWidget(self.drive_type_combo)
        row2_layout.addWidget(self.transmission_combo)
        row2_layout.addWidget(self.body_type_combo)

        car_layout.addRow("Гарантия - Привод - Трансмиссия - Тип кузова:", row2_layout)

        # Третья строка
        row3_layout = QHBoxLayout()
        self.seats_spin = QSpinBox()
        self.seats_spin.setRange(1, 10)
        self.seats_spin.setValue(5)
        self.doors_spin = QSpinBox()
        self.doors_spin.setRange(1, 10)
        self.doors_spin.setValue(4)
        self.bought_from_dealer_check = QCheckBox("Приобретался у оф.дилера")
        self.last_service_date_edit = QDateEdit()
        self.last_service_date_edit.setCalendarPopup(True)
        self.last_service_date_edit.setDate(QDate.currentDate())

        row3_layout.addWidget(self.seats_spin)
        row3_layout.addWidget(self.doors_spin)
        row3_layout.addWidget(self.bought_from_dealer_check)
        row3_layout.addWidget(self.last_service_date_edit)

        car_layout.addRow("Кол-во мест - Кол-во дверей - Дилер - Дата посл.обслуживания:", row3_layout)

        # Четвертая строка
        row4_layout = QHBoxLayout()
        self.interior_color_edit = QLineEdit()
        self.mileage_spin = QSpinBox()
        self.mileage_spin.setRange(0, 1000000)
        self.mileage_spin.setValue(0)
        self.vin_edit = QLineEdit()

        row4_layout.addWidget(self.interior_color_edit)
        row4_layout.addWidget(self.mileage_spin)
        row4_layout.addWidget(self.vin_edit)

        car_layout.addRow("Цвет салона - Пробег - VIN:", row4_layout)

        # Пятая строка
        row5_layout = QHBoxLayout()
        self.engine_type_combo = QComboBox()
        self.engine_type_combo.addItems([fuel.value for fuel in FuelType])
        self.engine_volume_edit = QLineEdit()
        self.engine_volume_edit.setPlaceholderText("1.6")
        self.engine_power_spin = QSpinBox()
        self.engine_power_spin.setRange(0, 1000)
        self.engine_power_spin.setValue(100)
        self.original_pts_check = QCheckBox("Оригинал ПТС")

        row5_layout.addWidget(self.engine_type_combo)
        row5_layout.addWidget(self.engine_volume_edit)
        row5_layout.addWidget(self.engine_power_spin)
        row5_layout.addWidget(self.original_pts_check)

        car_layout.addRow("Тип ДВС - Объем - л.с. - Оригинал ПТС:", row5_layout)

        # Шестая строка
        row6_layout = QHBoxLayout()
        self.owners_count_spin = QSpinBox()
        self.owners_count_spin.setRange(1, 20)
        self.owners_count_spin.setValue(1)
        self.registration_plates_edit = QLineEdit()
        self.pts_number_edit = QLineEdit()
        self.sts_number_edit = QLineEdit()

        row6_layout.addWidget(self.owners_count_spin)
        row6_layout.addWidget(self.registration_plates_edit)
        row6_layout.addWidget(self.pts_number_edit)
        row6_layout.addWidget(self.sts_number_edit)

        car_layout.addRow("Владельцев - Гос.номер - № ПТС - № СТС:", row6_layout)

        car_group.setLayout(car_layout)
        layout.addWidget(car_group)

        # Подключаем сигналы изменения данных
        self.connect_signals()

    def connect_signals(self):
        """Подключение сигналов изменения данных"""
        self.client_name_edit.textChanged.connect(self.save_data)
        self.client_phone_edit.textChanged.connect(self.save_data)
        self.additional_info_edit.textChanged.connect(self.save_data)

        self.brand_edit.textChanged.connect(self.save_data)
        self.model_edit.textChanged.connect(self.save_data)
        self.year_spin.valueChanged.connect(self.save_data)
        self.color_edit.textChanged.connect(self.save_data)
        self.on_warranty_check.stateChanged.connect(self.save_data)
        self.drive_type_combo.currentTextChanged.connect(self.save_data)
        self.transmission_combo.currentTextChanged.connect(self.save_data)
        self.body_type_combo.currentTextChanged.connect(self.save_data)
        self.seats_spin.valueChanged.connect(self.save_data)
        self.doors_spin.valueChanged.connect(self.save_data)
        self.bought_from_dealer_check.stateChanged.connect(self.save_data)
        self.last_service_date_edit.dateChanged.connect(self.save_data)
        self.interior_color_edit.textChanged.connect(self.save_data)
        self.mileage_spin.valueChanged.connect(self.save_data)
        self.vin_edit.textChanged.connect(self.save_data)
        self.engine_type_combo.currentTextChanged.connect(self.save_data)
        self.engine_volume_edit.textChanged.connect(self.save_data)
        self.engine_power_spin.valueChanged.connect(self.save_data)
        self.original_pts_check.stateChanged.connect(self.save_data)
        self.owners_count_spin.valueChanged.connect(self.save_data)
        self.registration_plates_edit.textChanged.connect(self.save_data)
        self.pts_number_edit.textChanged.connect(self.save_data)
        self.sts_number_edit.textChanged.connect(self.save_data)

    def load_data(self):
        """Загрузка данных из модели в форму"""
        # Клиент
        self.client_name_edit.setText(self.car_data.client_name)
        self.client_phone_edit.setText(self.car_data.client_phone)
        self.additional_info_edit.setText(self.car_data.additional_info)

        # Автомобиль
        self.brand_edit.setText(self.car_data.brand)
        self.model_edit.setText(self.car_data.model)
        self.year_spin.setValue(self.car_data.year)
        self.color_edit.setText(self.car_data.color)
        self.on_warranty_check.setChecked(self.car_data.on_warranty)
        self.drive_type_combo.setCurrentText(self.car_data.drive_type.value)
        self.transmission_combo.setCurrentText(self.car_data.transmission.value)
        self.body_type_combo.setCurrentText(self.car_data.body_type.value)
        self.seats_spin.setValue(self.car_data.seats)
        self.doors_spin.setValue(self.car_data.doors)
        self.bought_from_dealer_check.setChecked(self.car_data.bought_from_dealer)

        if self.car_data.last_service_date:
            qdate = QDate(self.car_data.last_service_date.year,
                          self.car_data.last_service_date.month,
                          self.car_data.last_service_date.day)
            self.last_service_date_edit.setDate(qdate)

        self.interior_color_edit.setText(self.car_data.interior_color)
        self.mileage_spin.setValue(self.car_data.mileage)
        self.vin_edit.setText(self.car_data.vin)
        self.engine_type_combo.setCurrentText(self.car_data.engine_type.value)
        self.engine_volume_edit.setText(str(self.car_data.engine_volume))
        self.engine_power_spin.setValue(self.car_data.engine_power)
        self.original_pts_check.setChecked(self.car_data.original_pts)
        self.owners_count_spin.setValue(self.car_data.owners_count)
        self.registration_plates_edit.setText(self.car_data.registration_plates)
        self.pts_number_edit.setText(self.car_data.pts_number)
        self.sts_number_edit.setText(self.car_data.sts_number)

    def save_data(self):
        """Сохранение данных из формы в модель"""
        try:
            # Клиент
            self.car_data.client_name = self.client_name_edit.text()
            self.car_data.client_phone = self.client_phone_edit.text()
            self.car_data.additional_info = self.additional_info_edit.text()

            # Автомобиль
            self.car_data.brand = self.brand_edit.text()
            self.car_data.model = self.model_edit.text()
            self.car_data.year = self.year_spin.value()
            self.car_data.color = self.color_edit.text()
            self.car_data.on_warranty = self.on_warranty_check.isChecked()

            # Преобразуем текстовые значения обратно в Enum
            drive_text = self.drive_type_combo.currentText()
            self.car_data.drive_type = DriveType(drive_text)

            trans_text = self.transmission_combo.currentText()
            self.car_data.transmission = TransmissionType(trans_text)

            body_text = self.body_type_combo.currentText()
            self.car_data.body_type = BodyType(body_text)

            self.car_data.seats = self.seats_spin.value()
            self.car_data.doors = self.doors_spin.value()
            self.car_data.bought_from_dealer = self.bought_from_dealer_check.isChecked()

            # Дата последнего обслуживания
            qdate = self.last_service_date_edit.date()
            self.car_data.last_service_date = qdate.toPyDate()

            self.car_data.interior_color = self.interior_color_edit.text()
            self.car_data.mileage = self.mileage_spin.value()
            self.car_data.vin = self.vin_edit.text()

            engine_text = self.engine_type_combo.currentText()
            self.car_data.engine_type = FuelType(engine_text)

            try:
                self.car_data.engine_volume = float(self.engine_volume_edit.text() or 1.6)
            except ValueError:
                pass

            self.car_data.engine_power = self.engine_power_spin.value()
            self.car_data.original_pts = self.original_pts_check.isChecked()
            self.car_data.owners_count = self.owners_count_spin.value()
            self.car_data.registration_plates = self.registration_plates_edit.text()
            self.car_data.pts_number = self.pts_number_edit.text()
            self.car_data.sts_number = self.sts_number_edit.text()

        except Exception as e:
            print(f"Ошибка при сохранении данных: {e}")