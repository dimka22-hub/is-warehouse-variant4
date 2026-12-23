import sys
from PyQt6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle(
            "ИС «Учет заявок автосервиса» — Вариант 4 (ККОТиП ЛПЗ №1)"
        )
        self.resize(700, 450)

        container = QWidget()
        layout = QVBoxLayout(container)

        self.lbl_info = QLabel(
            "Статус: Система инициализирована в виртуальном окружении venv"
        )
        self.btn_check = QPushButton("Рассчитать стоимость заказ-нарядов со скидкой")
        self.btn_check.clicked.connect(self.on_btn_click)

        layout.addWidget(self.lbl_info)
        layout.addWidget(self.btn_check)
        self.setCentralWidget(container)

    def on_btn_click(self):
        orders_count = 12
        base_service_cost = 2500.0
        discount_rate = 0.90
        total_revenue = 0.0

        for i in range(1, orders_count + 1):
            order_price = base_service_cost * discount_rate
            total_revenue += order_price

        self.lbl_info.setText(
            f"Итого по {orders_count} заказ-нарядам (со скидкой 10%): {total_revenue:.2f} руб."
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
