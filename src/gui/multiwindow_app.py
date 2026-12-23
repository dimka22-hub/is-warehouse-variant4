import sys
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QApplication,
    QDialog,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)


# ================= 1. МОДАЛЬНОЕ ДИАЛОГОВОЕ ОКНО (ВАРИАНТ 4) =================
class BookEditDialog(QDialog):
    # Сигнал передает словарь с валидированными данными учебника
    data_submitted = pyqtSignal(dict)

    def __init__(self, parent=None, item_data=None):
        super().__init__(parent)
        self.setWindowTitle("Карточка учебника — Электронная библиотека")
        self.setFixedSize(460, 380)
        self.setModal(True)  # Модальный режим

        self.is_edit_mode = item_data is not None

        layout = QVBoxLayout(self)

        # Поле 1: ISBN код
        layout.addWidget(QLabel("ISBN код учебника:"))
        self.txt_isbn = QLineEdit(self)
        self.txt_isbn.setPlaceholderText("Например: 978-5-00149-123-4")
        layout.addWidget(self.txt_isbn)

        # Поле 2: Название книги
        layout.addWidget(QLabel("Название книги:"))
        self.txt_title = QLineEdit(self)
        self.txt_title.setPlaceholderText("Введите название учебника...")
        layout.addWidget(self.txt_title)

        # Поле 3: Автор
        layout.addWidget(QLabel("Автор:"))
        self.txt_author = QLineEdit(self)
        self.txt_author.setPlaceholderText("Фамилия И.О. автора...")
        layout.addWidget(self.txt_author)

        # Поле 4: Год издания
        layout.addWidget(QLabel("Год издания:"))
        self.txt_year = QLineEdit(self)
        self.txt_year.setPlaceholderText("Например: 2025")
        layout.addWidget(self.txt_year)

        # Поле 5: Количество экземпляров
        layout.addWidget(QLabel("Количество экземпляров:"))
        self.txt_count = QLineEdit(self)
        self.txt_count.setPlaceholderText("Например: 25")
        layout.addWidget(self.txt_count)

        # Кнопки диалога
        btn_box = QHBoxLayout()
        self.btn_save = QPushButton("Сохранить", self)
        self.btn_cancel = QPushButton("Отмена", self)
        self.btn_save.setStyleSheet(
            "background-color: #2563eb; color: white; font-weight: bold; padding: 6px;"
        )

        self.btn_save.clicked.connect(self.on_save)
        self.btn_cancel.clicked.connect(self.reject)

        btn_box.addWidget(self.btn_save)
        btn_box.addWidget(self.btn_cancel)
        layout.addLayout(btn_box)

        # Заполнение полей, если открыт режим редактирования
        if self.is_edit_mode:
            self.txt_isbn.setText(item_data.get("isbn", ""))
            self.txt_isbn.setEnabled(False)  # ISBN код менять нельзя
            self.txt_title.setText(item_data.get("title", ""))
            self.txt_author.setText(item_data.get("author", ""))
            self.txt_year.setText(item_data.get("year", ""))
            self.txt_count.setText(item_data.get("count", ""))

    def on_save(self):
        isbn = self.txt_isbn.text().strip()
        title = self.txt_title.text().strip()
        author = self.txt_author.text().strip()
        year = self.txt_year.text().strip()
        count = self.txt_count.text().strip()

        if not isbn or not title or not author or not year or not count:
            QMessageBox.warning(
                self, "Ошибка ввода", "Все поля карточки учебника обязательны для заполнения!"
            )
            return

        if not year.isdigit() or not count.isdigit():
            QMessageBox.warning(
                self,
                "Ошибка ввода",
                "Поля «Год издания» и «Количество экземпляров» должны содержать только числа!",
            )
            return

        record = {
            "isbn": isbn,
            "title": title,
            "author": author,
            "year": year,
            "count": count,
        }
        self.data_submitted.emit(record)  # Отправка сигнала в главное окно
        self.accept()


# ================= 2. ГЛАВНОЕ ОКНО РЕЕСТРА ИС (ВАРИАНТ 4) =================
class MultiWindowApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(
            "ИС «Электронная библиотека учебников» — Вариант 4 (ЛПЗ №5)"
        )
        self.resize(950, 580)

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)

        # Панель действий
        action_layout = QHBoxLayout()
        self.btn_add = QPushButton("+ Добавить учебник")
        self.btn_edit = QPushButton("Редактировать выбранную")
        self.btn_delete = QPushButton("Удалить")

        self.btn_add.setStyleSheet(
            "background-color: #16a34a; color: white; font-weight: bold; padding: 6px;"
        )
        self.btn_edit.setStyleSheet(
            "background-color: #3b82f6; color: white; padding: 6px;"
        )
        self.btn_delete.setStyleSheet(
            "background-color: #ef4444; color: white; padding: 6px;"
        )

        self.btn_add.clicked.connect(self.open_add_dialog)
        self.btn_edit.clicked.connect(self.open_edit_dialog)
        self.btn_delete.clicked.connect(self.delete_selected)

        action_layout.addWidget(self.btn_add)
        action_layout.addWidget(self.btn_edit)
        action_layout.addWidget(self.btn_delete)
        action_layout.addStretch()
        main_layout.addLayout(action_layout)

        # Таблица реестра (5 столбцов по Варианту 4)
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(
            [
                "ISBN код",
                "Название книги",
                "Автор",
                "Год издания",
                "Количество экземпляров",
            ]
        )

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        main_layout.addWidget(self.table)

        # Строка состояния
        self.statusBar().showMessage(
            "Реестр электронной библиотеки инициализирован. Записей: 0"
        )

    def open_add_dialog(self):
        dialog = BookEditDialog(self)
        dialog.data_submitted.connect(self.handle_add_record)
        dialog.exec()

    def handle_add_record(self, data):
        row = self.table.rowCount()
        self.table.insertRow(row)
        self.table.setItem(row, 0, QTableWidgetItem(data["isbn"]))
        self.table.setItem(row, 1, QTableWidgetItem(data["title"]))
        self.table.setItem(row, 2, QTableWidgetItem(data["author"]))
        self.table.setItem(row, 3, QTableWidgetItem(data["year"]))
        self.table.setItem(row, 4, QTableWidgetItem(data["count"]))
        self.statusBar().showMessage(
            f"Добавлен учебник ISBN: {data['isbn']} | Всего записей: {self.table.rowCount()}"
        )

    def open_edit_dialog(self):
        curr_row = self.table.currentRow()
        if curr_row < 0:
            QMessageBox.warning(
                self, "Внимание", "Выберите строку для редактирования в таблице!"
            )
            return

        current_data = {
            "isbn": self.table.item(curr_row, 0).text(),
            "title": self.table.item(curr_row, 1).text(),
            "author": self.table.item(curr_row, 2).text(),
            "year": self.table.item(curr_row, 3).text(),
            "count": self.table.item(curr_row, 4).text(),
        }

        dialog = BookEditDialog(self, item_data=current_data)
        dialog.data_submitted.connect(
            lambda updated_data: self.handle_update_record(
                curr_row, updated_data
            )
        )
        dialog.exec()

    def handle_update_record(self, row, data):
        self.table.setItem(row, 1, QTableWidgetItem(data["title"]))
        self.table.setItem(row, 2, QTableWidgetItem(data["author"]))
        self.table.setItem(row, 3, QTableWidgetItem(data["year"]))
        self.table.setItem(row, 4, QTableWidgetItem(data["count"]))
        self.statusBar().showMessage(f"Обновлен учебник ISBN: {data['isbn']}")

    def delete_selected(self):
        curr_row = self.table.currentRow()
        if curr_row < 0:
            QMessageBox.warning(
                self, "Внимание", "Выберите строку для удаления!"
            )
            return
        isbn = self.table.item(curr_row, 0).text()
        confirm = QMessageBox.question(
            self,
            "Подтверждение",
            f"Вы действительно хотите удалить учебник с ISBN {isbn}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if confirm == QMessageBox.StandardButton.Yes:
            self.table.removeRow(curr_row)
            self.statusBar().showMessage(
                f"Удален учебник ISBN: {isbn} | Всего записей: {self.table.rowCount()}"
            )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MultiWindowApp()
    window.show()
    sys.exit(app.exec())
