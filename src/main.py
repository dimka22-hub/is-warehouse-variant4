import sys
from PyQt6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QHeaderView,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)
from database.db_manager import DBManager


class WarehouseApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(
            "ИС «Складской учет товаров» (БД SQLite + DAL) | Вариант 4"
        )
        self.resize(1000, 560)

        try:
            self.db = DBManager()
        except Exception as e:
            QMessageBox.critical(
                self, "Критический сбой БД", f"Не удалось инициализировать базу данных:\n{e}"
            )
            sys.exit(1)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # Панель инструментов
        top_panel = QHBoxLayout()
        self.btn_refresh = QPushButton("Обновить данные из базы")
        self.btn_refresh.setStyleSheet(
            "background-color: #2563eb; color: white; font-weight: bold; padding: 6px 12px;"
        )
        self.btn_refresh.clicked.connect(self.load_data)
        top_panel.addWidget(self.btn_refresh)
        top_panel.addStretch()
        layout.addLayout(top_panel)

        # Таблица
        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(
            [
                "Артикул",
                "Наименование товара",
                "Поставщик",
                "Складская зона",
                "Цена (руб.)",
                "Остаток (шт.)",
            ]
        )
        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        layout.addWidget(self.table)

        self.load_data()

    def load_data(self):
        try:
            records = self.db.fetch_all_products()
            self.table.setRowCount(0)
            for row_idx, r in enumerate(records):
                self.table.insertRow(row_idx)
                self.table.setItem(row_idx, 0, QTableWidgetItem(r["article"]))
                self.table.setItem(row_idx, 1, QTableWidgetItem(r["title"]))
                self.table.setItem(row_idx, 2, QTableWidgetItem(r["supplier_name"]))
                self.table.setItem(row_idx, 3, QTableWidgetItem(r["zone_name"]))
                self.table.setItem(row_idx, 4, QTableWidgetItem(f"{r['price']:,.2f}"))
                self.table.setItem(row_idx, 5, QTableWidgetItem(str(r["quantity"])))

            self.statusBar().showMessage(
                f"Данные успешно загружены из БД (JOIN 3 таблиц). Всего записей: {len(records)}"
            )
        except Exception as e:
            QMessageBox.critical(
                self, "Ошибка выполнения запроса", f"Сбой при считывании данных:\n{e}"
            )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet("""
        QMainWindow, QWidget { background-color: #0f172a; color: #f8fafc; font-family: Segoe UI; font-size: 13px; }
        QTableWidget { background-color: #1e293b; color: #f1f5f9; gridline-color: #334155; selection-background-color: #2563eb; }
        QHeaderView::section { background-color: #334155; color: #f8fafc; padding: 6px; font-weight: bold; border: 1px solid #475569; }
        QPushButton { background-color: #2563eb; color: white; border-radius: 5px; padding: 6px 14px; font-weight: bold; }
        QPushButton:hover { background-color: #1d4ed8; }
        QStatusBar { background-color: #1e293b; color: #94a3b8; }
    """)
    w = WarehouseApp()
    w.show()
    sys.exit(app.exec())

