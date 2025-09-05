from PyQt5.QtWidgets import (QMainWindow, QTabWidget, QVBoxLayout,
                             QWidget, QStatusBar, QToolBar, QAction)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon
from core.models import current_inspection
from ui.tabs.general_info_tab import GeneralInfoTab
from ui.tabs.general_info_tab import GeneralInfoTab
from ui.tabs.equipment_tab import EquipmentTab
from ui.tabs.test_drive_tab import TestDriveTab

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_inspection = current_inspection
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Чек-лист осмотра автомобиля")
        self.setGeometry(100, 100, 1200, 800)

        # Создаем центральный виджет и layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Создаем вкладки
        self.tab_widget = QTabWidget()
        layout.addWidget(self.tab_widget)

        # Добавляем вкладки
        self.add_tabs()

        # Создаем тулбар
        self.create_toolbar()

        # Статус бар
        self.statusBar().showMessage("Готово к работе")

    def add_tabs(self):
        """Добавление всех вкладок"""
        # Первая вкладка - основная информация
        self.general_info_tab = GeneralInfoTab()
        self.tab_widget.addTab(self.general_info_tab, "Основная информация")

        # Вторая вкладка - комплектация
        self.equipment_tab = EquipmentTab()
        self.tab_widget.addTab(self.equipment_tab, "Комплектация")

        # Третья вкладка - тест-драйв
        self.test_drive_tab = TestDriveTab()
        self.tab_widget.addTab(self.test_drive_tab, "Тест-драйв")

        # Остальные вкладки пока заглушки
        placeholder = QWidget()
        self.tab_widget.addTab(placeholder, "Внешний осмотр")
        self.tab_widget.addTab(placeholder, "Салон")
        self.tab_widget.addTab(placeholder, "Юридическая чистота")
        self.tab_widget.addTab(placeholder, "Техническое состояние")
        self.tab_widget.addTab(placeholder, "Итоги")

    def create_toolbar(self):
        """Создание панели инструментов"""
        toolbar = QToolBar("Главная панель")
        self.addToolBar(toolbar)

        # Действие сохранения
        save_action = QAction("Сохранить", self)
        save_action.setShortcut("Ctrl+S")
        save_action.triggered.connect(self.save_inspection)
        toolbar.addAction(save_action)

        # Действие экспорта
        export_action = QAction("Экспорт в PDF", self)
        export_action.setShortcut("Ctrl+P")
        export_action.triggered.connect(self.export_to_pdf)
        toolbar.addAction(export_action)

    def save_inspection(self):
        """Сохранение осмотра"""
        self.statusBar().showMessage("Данные сохранены")

    def export_to_pdf(self):
        """Экспорт в PDF"""
        self.statusBar().showMessage("PDF создан")