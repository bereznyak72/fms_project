from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton, QTextEdit, QMessageBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from services.services import RoadMapService

from datetime import date


class RoadMapWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.service = RoadMapService()
        self.setWindowTitle("Дорожная карта")
        self.resize(700, 480)
        self.setStyleSheet("""
            QWidget { background-color: #f5f7fa; font-family: Segoe UI, Arial; }
            QLabel { color: #2c3e50; }
            QPushButton {
                background-color: #27ae60; color: white; padding: 12px;
                border-radius: 6px; font-size: 14px; font-weight: bold;
            }
            QPushButton:hover { background-color: #219a52; }
            QTextEdit {
                background: white; border: 1px solid #bdc3c7; border-radius: 6px;
                padding: 10px; font-size: 13px;
            }
        """)

        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(25, 20, 25, 20)

        title = QLabel("Дорожная карта")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        btn = QPushButton("Сформировать по последней анкете")
        btn.clicked.connect(self.generate)
        layout.addWidget(btn)

        self.result = QTextEdit()
        self.result.setReadOnly(True)
        self.result.setPlaceholderText("Здесь появится дорожная карта...")
        layout.addWidget(self.result)

        self.setLayout(layout)

    def generate(self):
        try:
            roadmap = self.service.create_for_last_questionnaire()
            if not roadmap or not roadmap.elements:
                raise ValueError("Не удалось сформировать элементы дорожной карты")

            today = date.today()
            text = "Дорожная карта сформирована:\n\n"
            overdue_count = 0

            for i, el in enumerate(roadmap.elements, 1):
                status = ""
                if el.deadline < today:
                    status = "  ⚠️ ПРОСРОЧЕНО"
                    overdue_count += 1
                elif el.deadline == today:
                    status = "  ⚠️ Срок сегодня"
                text += f"{i}. {el.content}\n"
                text += f"   Срок: до {el.deadline.strftime('%d.%m.%Y')}{status}\n\n"

            if overdue_count:
                text += f"\nВнимание: {overdue_count} пункт(ов) просрочено. Необходимо срочно выполнить действия."

            self.result.setText(text)
        except ValueError as e:
            QMessageBox.warning(self, "Невозможно сформировать", str(e))
            self.result.clear()
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Произошла ошибка при формировании карты:\n{e}")
            self.result.clear()
