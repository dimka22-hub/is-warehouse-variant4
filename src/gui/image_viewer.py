import os
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QTransform
from PyQt6.QtWidgets import (
    QApplication,
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class ImageViewerWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("ЛПЗ №3: Паспорт учебной аудитории — Вариант 4")
        self.resize(850, 580)

        self.current_pixmap = None
        self.file_name = "не выбран"
        self.scale_factor = 1.0
        self.rotation_angle = 0
        self.flip_h = False
        self.flip_v = False

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)

        # 1. Заголовок (Вариант 4)
        lbl_head = QLabel(
            "Паспорт учебной аудитории (План эвакуации) — Визуализация"
        )
        lbl_head.setStyleSheet(
            "font-size: 16px; font-weight: bold; color: #1e293b;"
        )
        main_layout.addWidget(lbl_head)

        # 2. Область вывода изображения
        self.img_frame = QFrame()
        self.img_frame.setFrameShape(QFrame.Shape.Box)
        self.img_frame.setStyleSheet(
            "background-color: #f8fafc; border: 2px dashed #cbd5e1;"
        )
        frame_layout = QVBoxLayout(self.img_frame)

        self.lbl_image = QLabel(
            "План эвакуации не загружен. Нажмите 'Выбрать файл...'"
        )
        self.lbl_image.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_image.setStyleSheet("color: #64748b; font-size: 13px;")
        frame_layout.addWidget(self.lbl_image)
        main_layout.addWidget(self.img_frame, stretch=1)

        # 3. Информационная панель
        self.lbl_info = QLabel("Файл: не выбран | Масштаб: 100% | Угол: 0°")
        self.lbl_info.setStyleSheet("color: #334155; font-weight: bold;")
        main_layout.addWidget(self.lbl_info)

        # 4. Панель кнопок управления
        ctrl_layout = QHBoxLayout()
        self.btn_load = QPushButton("Выбрать файл...")
        self.btn_zoom_in = QPushButton("Увеличить (+)")
        self.btn_zoom_out = QPushButton("Уменьшить (-)")
        self.btn_rotate = QPushButton("Повернуть 90°")
        self.btn_flip_h = QPushButton("Отразить по горизонтали")
        self.btn_flip_v = QPushButton("Отразить по вертикали")
        self.btn_reset = QPushButton("Сброс")

        self.btn_load.clicked.connect(self.load_image)
        self.btn_zoom_in.clicked.connect(lambda: self.adjust_scale(1.2))
        self.btn_zoom_out.clicked.connect(lambda: self.adjust_scale(0.8))
        self.btn_rotate.clicked.connect(self.rotate_image)
        self.btn_flip_h.clicked.connect(self.toggle_flip_h)
        self.btn_flip_v.clicked.connect(self.toggle_flip_v)
        self.btn_reset.clicked.connect(self.reset_image)

        ctrl_layout.addWidget(self.btn_load)
        ctrl_layout.addWidget(self.btn_zoom_in)
        ctrl_layout.addWidget(self.btn_zoom_out)
        ctrl_layout.addWidget(self.btn_rotate)
        ctrl_layout.addWidget(self.btn_flip_h)
        ctrl_layout.addWidget(self.btn_flip_v)
        ctrl_layout.addWidget(self.btn_reset)
        main_layout.addLayout(ctrl_layout)

    def load_image(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите файл плана эвакуации",
            "",
            "Изображения (*.png *.jpg *.jpeg *.bmp *.webp);;Все файлы (*.*)",
        )
        if file_path:
            self.current_pixmap = QPixmap(file_path)
            if self.current_pixmap.isNull():
                QMessageBox.critical(
                    self, "Ошибка", "Не удалось загрузить выбранный файл!"
                )
                return
            self.file_name = os.path.basename(file_path)
            self.reset_image()

    def update_view(self):
        if not self.current_pixmap:
            return

        transform = QTransform()
        sx = -1 if self.flip_h else 1
        sy = -1 if self.flip_v else 1
        transform.scale(sx, sy)
        transform.rotate(self.rotation_angle)

        transformed = self.current_pixmap.transformed(
            transform, Qt.TransformationMode.SmoothTransformation
        )

        new_w = int(transformed.width() * self.scale_factor)
        new_h = int(transformed.height() * self.scale_factor)

        scaled = transformed.scaled(
            new_w,
            new_h,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )
        self.lbl_image.setPixmap(scaled)

        mirror_status = []
        if self.flip_h:
            mirror_status.append("Гориз.")
        if self.flip_v:
            mirror_status.append("Вертик.")
        mirror_text = ", ".join(mirror_status) if mirror_status else "Нет"

        self.lbl_info.setText(
            f"Файл: {self.file_name} | Масштаб: {int(self.scale_factor * 100)}% | "
            f"Угол: {self.rotation_angle}° | Отражение: {mirror_text}"
        )

    def adjust_scale(self, factor):
        if self.current_pixmap:
            self.scale_factor = max(0.2, min(4.0, self.scale_factor * factor))
            self.update_view()

    def rotate_image(self):
        if self.current_pixmap:
            self.rotation_angle = (self.rotation_angle + 90) % 360
            self.update_view()

    def toggle_flip_h(self):
        if self.current_pixmap:
            self.flip_h = not self.flip_h
            self.update_view()

    def toggle_flip_v(self):
        if self.current_pixmap:
            self.flip_v = not self.flip_v
            self.update_view()

    def reset_image(self):
        self.scale_factor = 1.0
        self.rotation_angle = 0
        self.flip_h = False
        self.flip_v = False
        self.update_view()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = ImageViewerWindow()
    win.show()
    sys.exit(app.exec())
