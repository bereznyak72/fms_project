from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QStackedWidget, QComboBox, QDateEdit,
    QTextEdit, QMessageBox, QFrame
)
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QFont
from datetime import date
from services.services import QuestionnaireService, RoadMapService


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ФМС — Программа переселения соотечественников")
        self.resize(680, 520)
        self.setStyleSheet("""
            QMainWindow { background-color: #f0f2f5; }
            QLabel { color: #1a1a2e; }
            QPushButton {
                background-color: #4a6fa5; color: white; padding: 12px 20px;
                border-radius: 8px; font-size: 14px; font-weight: bold; border: none;
            }
            QPushButton:hover { background-color: #3d5a80; }
            QPushButton#backBtn {
                background-color: #6c757d;
            }
            QPushButton#backBtn:hover { background-color: #5a6268; }
            QPushButton#primaryBtn { background-color: #2ecc71; }
            QPushButton#primaryBtn:hover { background-color: #27ae60; }
            QComboBox, QDateEdit {
                padding: 10px; border: 1px solid #ced4da; border-radius: 6px;
                background: white; font-size: 14px;
            }
            QTextEdit {
                background: white; border: 1px solid #ced4da; border-radius: 8px;
                padding: 12px; font-size: 13px;
            }
        """)

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.q_service = QuestionnaireService()
        self.r_service = RoadMapService()

        self._build_menu()
        self._build_questionnaire()
        self._build_roadmap()

        self.stack.setCurrentIndex(0)

    def _build_menu(self):
        page = QWidget()
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(20)
        layout.setContentsMargins(60, 40, 60, 40)

        title = QLabel("Система поддержки участников\nпрограммы переселения")
        title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        subtitle = QLabel("Выберите действие")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #6c757d; font-size: 14px;")
        layout.addWidget(subtitle)

        btn1 = QPushButton("Заполнить анкету")
        btn1.clicked.connect(lambda: self.stack.setCurrentIndex(1))
        layout.addWidget(btn1)

        btn2 = QPushButton("Получить дорожную карту")
        btn2.clicked.connect(lambda: self.stack.setCurrentIndex(2))
        layout.addWidget(btn2)

        page.setLayout(layout)
        self.stack.addWidget(page)

    def _build_questionnaire(self):
        page = QWidget()
        layout = QVBoxLayout()
        layout.setSpacing(14)
        layout.setContentsMargins(40, 25, 40, 25)

        top = QHBoxLayout()
        back = QPushButton("← Назад")
        back.setObjectName("backBtn")
        back.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        top.addWidget(back)
        top.addStretch()
        layout.addLayout(top)

        title = QLabel("Заполнение анкеты")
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
        btn.setObjectName("primaryBtn")
        btn.clicked.connect(self._submit_questionnaire)
        layout.addWidget(btn)

        layout.addStretch()
        page.setLayout(layout)
        self.stack.addWidget(page)

    def _build_roadmap(self):
        page = QWidget()
        layout = QVBoxLayout()
        layout.setSpacing(14)
        layout.setContentsMargins(40, 25, 40, 25)

        top = QHBoxLayout()
        back = QPushButton("← Назад")
        back.setObjectName("backBtn")
        back.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        top.addWidget(back)
        top.addStretch()
        layout.addLayout(top)

        title = QLabel("Дорожная карта")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        btn = QPushButton("Сформировать по последней анкете")
        btn.setObjectName("primaryBtn")
        btn.clicked.connect(self._generate_roadmap)
        layout.addWidget(btn)

        self.result = QTextEdit()
        self.result.setReadOnly(True)
        self.result.setPlaceholderText("Здесь появится дорожная карта...")
        layout.addWidget(self.result)

        page.setLayout(layout)
        self.stack.addWidget(page)

    def _submit_questionnaire(self):
        status = self.status_combo.currentText()
        arrival = self.date_edit.date().toPyDate()
        try:
            self.q_service.submit(status, arrival)
            QMessageBox.information(
                self, "Успех",
                "Анкета успешно сохранена.\nТеперь можно получить дорожную карту."
            )
            self.stack.setCurrentIndex(0)
        except ValueError as e:
            QMessageBox.warning(self, "Ошибка ввода", str(e))
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить анкету:\n{e}")

    def _generate_roadmap(self):
        try:
            roadmap = self.r_service.create_for_last_questionnaire()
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
