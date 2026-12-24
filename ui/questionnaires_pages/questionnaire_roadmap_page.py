from PyQt6.QtCore import QDate, Qt, pyqtSignal
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QComboBox,
    QDateEdit,
    QPushButton,
    QMessageBox,
)

class QuestionnaireRoadMapPage(QWidget):
    submitted = pyqtSignal(list, object)

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        layout.setSpacing(14)
        layout.setContentsMargins(40, 25, 40, 25)

        title = QLabel("Заполнение анкеты")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        layout.addWidget(QLabel("Статус:"))

        self.status_combo = QComboBox()
        self.status_combo.addItem("Не участник", None)
        self.status_combo.addItem("Участник программы", "участник_программы_переселения")
        self.status_combo.addItem("Член семьи участника", "член_семьи_программы_переселения")
        layout.addWidget(self.status_combo)

        layout.addWidget(QLabel("Дата прибытия в место проживания:"))

        self.date_edit = QDateEdit()
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setDisplayFormat("dd.MM.yyyy")
        layout.addWidget(self.date_edit)

        btn = QPushButton("Отправить данные")
        btn.setObjectName("primaryBtn")
        btn.clicked.connect(self._submit)
        layout.addWidget(btn)

        layout.addStretch()
        self.setLayout(layout)

    def _submit(self):
        status = self.status_combo.currentData()
        tags = [status] if status is not None else []
        arrival = self.date_edit.date().toPyDate()

        if arrival.year < 2000 or arrival.year > 2100:
            QMessageBox.warning(
                self,
                "Ошибка",
                "Укажите корректный год (2000–2100)"
            )
            return
        self.submitted.emit(tags, arrival)