from datetime import date
from typing import Optional, List, Dict
from enum import Enum
from pydantic import BaseModel


class DriveType(str, Enum):
    FRONT = "Передний"
    REAR = "Задний"
    FULL = "Полный"


class TransmissionType(str, Enum):
    MANUAL = "Механическая"
    AUTOMATIC = "Автоматическая"
    ROBOT = "Роботизированная"
    CVT = "Вариатор"


class BodyType(str, Enum):
    SEDAN = "Седан"
    HATCHBACK = "Хэтчбек"
    UNIVERSAL = "Универсал"
    SUV = "Внедорожник"
    COUPE = "Купе"
    MINIVAN = "Минивэн"


class FuelType(str, Enum):
    GASOLINE = "Бензин"
    DIESEL = "Дизель"
    ELECTRO = "Электро"
    HYBRID = "Гибрид"


class DefectType(str, Enum):
    SCRATCH = "Царапина"
    DENT = "Вмятина"
    SCRATCH_DENT = "Вмятина с царапиной"
    CHIP = "Скол"


class CarData(BaseModel):
    # Раздел 1: Клиент
    client_name: str = ""
    client_phone: str = ""
    additional_info: str = ""

    # Раздел 2: Автомобиль
    brand: str = ""
    model: str = ""
    year: int = 2024
    color: str = ""
    on_warranty: bool = False
    drive_type: DriveType = DriveType.FRONT
    transmission: TransmissionType = TransmissionType.MANUAL
    body_type: BodyType = BodyType.SEDAN
    seats: int = 5
    doors: int = 4
    bought_from_dealer: bool = False
    last_service_date: Optional[date] = None
    interior_color: str = ""
    mileage: int = 0
    vin: str = ""
    engine_type: FuelType = FuelType.GASOLINE
    engine_volume: float = 1.6
    engine_power: int = 100
    original_pts: bool = True
    owners_count: int = 1
    registration_plates: str = ""
    pts_number: str = ""
    sts_number: str = ""


class EquipmentData(BaseModel):
    # Климат и кондиционер
    climate_control: bool = False
    air_conditioning: bool = False

    # Оптика
    xenon_lights: bool = False
    headlight_washers: bool = False
    fog_lights: bool = False
    mirror_heating: bool = False
    windshield_heating: bool = False
    steering_wheel_heating: bool = False

    # Зеркала
    mirror_electric_adjust: bool = False
    mirror_electric_folding: bool = False

    # Защита
    bumper_grille: bool = False
    engine_guard: bool = False

    # Замки и безопасность
    central_locking: bool = False
    parktronic_front: bool = False
    parktronic_rear: bool = False
    rear_view_camera: bool = False

    # Внешние элементы
    roof_rails: bool = False
    sunroof: bool = False
    panoramic_roof: bool = False
    roof_rack: bool = False
    alloy_wheels: bool = False
    wheel_caps: bool = False
    wheel_locks: bool = False
    window_tinting: bool = False

    # Салон
    leather_interior: bool = False
    combined_interior: bool = False
    fabric_interior: bool = False
    seat_heating_front: bool = False
    seat_heating_rear: bool = False
    seat_electric_adjust: bool = False
    seat_ventilation: bool = False
    seat_memory: bool = False
    adjustable_steering: bool = False
    multifunction_steering: bool = False
    power_steering: bool = False
    electric_windows: bool = False

    # Ковры
    rubber_mats: bool = False
    velour_mats: bool = False

    # Мультимедиа
    audio_player: bool = False
    multimedia_system: bool = False
    navigation: bool = False
    dvd: bool = False
    tv: bool = False
    ceiling_monitor: bool = False
    headrest_monitors: bool = False
    bluetooth: bool = False

    # Датчики и системы
    light_sensor: bool = False
    rain_sensor: bool = False
    cruise_control: bool = False

    # Безопасность
    airbag_front: bool = False
    airbag_side: bool = False
    abs: bool = False
    traction_control: bool = False
    esp: bool = False
    preheater: bool = False
    immobilizer: bool = False
    hood_lock: bool = False
    gearbox_lock: bool = False
    satellite_alarm: bool = False
    alarm_system: bool = False

    # Документы и ключи
    service_book: bool = False
    user_manual: bool = False
    second_key_set: bool = False

class InspectionData(BaseModel):
    """Основной класс для хранения всех данных осмотра"""
    inspection_number: str = "001"
    inspection_date: date = date.today()

    car_data: CarData = CarData()
    equipment_data: EquipmentData = EquipmentData()  # Добавьте эту строку
    # test_drive_data: TestDriveData = TestDriveData()
    # exterior_data: ExteriorData = ExteriorData()
    # ... и так для всех разделов

    # Раздел 8: Итоги
    overall_rating: int = 5
    estimated_price: float = 0.0
    final_price: float = 0.0
    defects_list: List[str] = []
    repair_costs: List[float] = []

class TestDriveData(BaseModel):
    # Проверка при тест-драйве
    engine_noise: bool = False
    transmission_work: bool = False
    navigation_work: bool = False
    power_steering_work: bool = False
    pull_to_side: bool = False
    brake_pull: bool = False
    brake_vibration: bool = False
    driving_noise: bool = False
    clutch_work: bool = False

    # Проверка после тест-драйва
    additional_equipment_work: bool = False
    keys_check: bool = False
    body_repairs: bool = False
    windows_mirrors_work: bool = False
    seats_steering_adjust: bool = False
    rear_seats_fold: bool = False
    seatbelts_work: bool = False


class InspectionData(BaseModel):
    """Основной класс для хранения всех данных осмотра"""
    inspection_number: str = "001"
    inspection_date: date = date.today()

    car_data: CarData = CarData()
    equipment_data: EquipmentData = EquipmentData()
    test_drive_data: TestDriveData = TestDriveData()  # Добавьте эту строку
    # exterior_data: ExteriorData = ExteriorData()
    # ... и так для всех разделов

    # Раздел 8: Итоги
    overall_rating: int = 5
    estimated_price: float = 0.0
    final_price: float = 0.0
    defects_list: List[str] = []
    repair_costs: List[float] = []



# Глобальная переменная для текущего осмотра
current_inspection = InspectionData()