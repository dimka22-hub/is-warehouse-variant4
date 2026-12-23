import sys
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QKeySequence
from PyQt6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QMessageBox,
    QStatusBar,
    QTextEdit,
    QToolBar,
    QVBoxLayout,
    QWidget,
)


class MenuSystemWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("ЛПЗ №4: Навигация и меню ИС ККОТИП (Вариант 4)")
        self.resize(850, 550)

        # Центральный виджет — рабочий журнал операций
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        layout.addWidget(
            QLabel("Журнал команд оператора информационной системы:")
        )
        self.log_area = QTextEdit()
        self.log_area.setReadOnly(True)
        layout.addWidget(self.log_area)

        # Инициализация строки состояния
        self.status = QStatusBar()
        self.setStatusBar(self.status)
        self.status.showMessage(
            "Система готова. Ожидание команды пользователя..."
        )

        # Построение меню и тулбара
        self.create_actions()
        self.create_menus()
        self.create_toolbars()

    def create_actions(self):
        # 1. Действие 'Новая запись'
        self.act_new = QAction("&Новая запись", self)
        self.act_new.setShortcut(QKeySequence("Ctrl+N"))
        self.act_new.setStatusTip("Создать новую запись в журнале учета")
        self.act_new.triggered.connect(
            lambda: self.log_action("Вызвана команда: [Создать запись]")
        )

        # 2. Действие 'Сохранить'
        self.act_save = QAction("&Сохранить", self)
        self.act_save.setShortcut(QKeySequence("Ctrl+S"))
        self.act_save.setStatusTip("Зафиксировать изменения в базе данных")
        self.act_save.triggered.connect(
            lambda: self.log_action("Вызвана команда: [Сохранить в БД]")
        )

        # 3. Действие 'Очистить журнал'
        self.act_clear = QAction("&Очистить журнал", self)
        self.act_clear.setShortcut(QKeySequence("Ctrl+L"))
        self.act_clear.setStatusTip("Очистить поле журнала команд")
        self.act_clear.triggered.connect(self.log_area.clear)

        # 4. Двухпозиционное действие 'Режим только для чтения'
        self.act_readonly = QAction("Заблокировать интерфейс", self)
        self.act_readonly.setCheckable(True)
        self.act_readonly.triggered.connect(self.toggle_mode)

        # 5. Выход
        self.act_exit = QAction("&Выход из системы", self)
        self.act_exit.setShortcut(QKeySequence("Ctrl+Q"))
        self.act_exit.triggered.connect(self.close)

        # --- Действия индивидуального Варианта 4 (Учебная часть) ---
        self.act_groups = QAction("Группы", self)
        self.act_groups.setStatusTip("Открыть справочник учебных групп")
        self.act_groups.triggered.connect(
            lambda: self.log_action("Учебная часть: открыт раздел [Группы]")
        )

        self.act_schedule = QAction("Расписание пар", self)
        self.act_schedule.setStatusTip("Просмотр и редактирование расписания занятий")
        self.act_schedule.triggered.connect(
            lambda: self.log_action("Учебная часть: открыт раздел [Расписание пар]")
        )

        self.act_session = QAction("Сессия", self)
        self.act_session.setStatusTip("Управление экзаменационной сессией")
        self.act_session.triggered.connect(
            lambda: self.log_action("Учебная часть: открыт раздел [Сессия]")
        )

        self.act_vedomost = QAction("Формирование экзаменационной ведомости", self)
        self.act_vedomost.setShortcut(QKeySequence("F7"))
        self.act_vedomost.setStatusTip(
            "Сформировать экзаменационную ведомость по группе (F7)"
        )
        self.act_vedomost.triggered.connect(
            lambda: self.log_action(
                "Учебная часть: [Формирование экзаменационной ведомости] (F7)"
            )
        )

    def create_menus(self):
        menu_bar = self.menuBar()

        # Меню 'Файл'
        file_menu = menu_bar.addMenu("&Файл")
        file_menu.addAction(self.act_new)
        file_menu.addAction(self.act_save)
        file_menu.addSeparator()

        # Вложенное подменю 'Экспорт'
        export_sub = file_menu.addMenu("Экспорт отчета...")
        act_exp_excel = QAction("В формат MS Excel (.xlsx)", self)
        act_exp_excel.triggered.connect(
            lambda: self.log_action("Экспорт в Excel завершен")
        )
        act_exp_pdf = QAction("В формат PDF (.pdf)", self)
        act_exp_pdf.triggered.connect(
            lambda: self.log_action("Экспорт в PDF завершен")
        )
        export_sub.addAction(act_exp_excel)
        export_sub.addAction(act_exp_pdf)

        file_menu.addSeparator()
        file_menu.addAction(self.act_exit)

        # Меню 'Правка'
        edit_menu = menu_bar.addMenu("&Правка")
        edit_menu.addAction(self.act_clear)
        edit_menu.addAction(self.act_readonly)

        # Индивидуальное меню Варианта 4: 'Учебная часть'
        study_menu = menu_bar.addMenu("&Учебная часть")
        study_menu.addAction(self.act_groups)
        study_menu.addAction(self.act_schedule)
        study_menu.addAction(self.act_session)
        study_menu.addSeparator()
        study_menu.addAction(self.act_vedomost)

        # Меню 'Справка'
        help_menu = menu_bar.addMenu("&Справка")
        act_about = QAction("&О системе...", self)
        act_about.triggered.connect(self.show_about)
        help_menu.addAction(act_about)

    def create_toolbars(self):
        toolbar = QToolBar("Панель быстрого доступа")
        toolbar.setMovable(True)
        self.addToolBar(toolbar)

        toolbar.addAction(self.act_new)
        toolbar.addAction(self.act_save)
        toolbar.addSeparator()
        toolbar.addAction(self.act_vedomost)
        toolbar.addSeparator()
        toolbar.addAction(self.act_clear)

    def log_action(self, message):
        self.log_area.append(message)
        self.status.showMessage(f"Статус: {message}", 4000)

    def toggle_mode(self, checked):
        state = "ВКЛЮЧЕН" if checked else "ОТКЛЮЧЕН"
        self.act_new.setEnabled(not checked)
        self.act_save.setEnabled(not checked)
        self.act_vedomost.setEnabled(not checked)
        self.log_action(f"Режим блокировки: {state}")

    def show_about(self):
        QMessageBox.information(
            self,
            "О системе",
            "Информационная система ККОТиП\nВерсия 1.0 (PyQt6 Architecture)\nПодсистема: Учебная часть (Вариант 4)",
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MenuSystemWindow()
    win.show()
    sys.exit(app.exec())
