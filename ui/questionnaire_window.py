from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QDateEdit, QPushButton,
    QMessageBox, QComboBox, QFrame
)
from PyQt6.QtCore import QDate, Qt
from PyQt6.QtGui import QFont
from services.services import QuestionnaireService

from datetime import date


class QuestionnaireWindow(QWidget):
    def __init__(self, on_saved=None):
        super().__init__()
        self.service = QuestionnaireService()
        self.on_saved = on_saved
        self.setWindowTitle("Заполнение анкеты")
        self.resize(520, 340)
        self.setStyleSheet("""
            QWidget { background-color: #f5f7fa; font-family: Segoe UI, Arial; }
            QLabel { color: #2c3e50; font-size: 14px; }
            QComboBox, QDateEdit {
                padding: 8px; border: 1px solid #bdc3c7; border-radius: 6px;
                background: white; font-size: 13px;
            }
            QPushButton {
                background-color: #3498db; color: white; padding: 10px;
                border-radius: 6px; font-size: 14px; font-weight: bold;
            }
            QPushButton:hover { background-color: #2980b9; }
        """)

        layout = QVBoxLayout()
        layout.setSpacing(12)
        layout.setContentsMargins(30, 25, 30, 25)

        title = QLabel("Анкета участника программы переселения")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        layout.addWidget(QLabel("Статус:"))
        self.status_combo = QComboBox()
        self.status_combo.addItems(["Участник программы", "Член семьи участника"])
        layout.addWidget(self.status_combo)

        layout.addWidget(QLabel("Дата прибытия в место проживания:"))
        self.date_edit = QDateEdit()
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setDisplayFormat("dd.MM.yyyy")
        layout.addWidget(self.date_edit)

        btn = QPushButton("Отправить данные")
        btn.clicked.connect(self.submit)
        layout.addWidget(btn)

        self.setLayout(layout)

    def submit(self):
        status = self.status_combo.currentText()
        arrival = self.date_edit.date().toPyDate()
        try:
            self.service.submit(status, arrival)
            QMessageBox.information(
                self, "Успех",
                "Анкета успешно сохранена.\nТеперь можно получить дорожную карту."
            )
            if self.on_saved:
                self.on_saved()
            self.close()
        except ValueError as e:
            QMessageBox.warning(self, "Ошибка ввода", str(e))
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить анкету:\n{e}")
