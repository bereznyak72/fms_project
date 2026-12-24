from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTextEdit,
)


class QuestionnaireRecommedationPage(QWidget):

    back_requested = pyqtSignal()

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        layout.setSpacing(14)
        layout.setContentsMargins(40, 25, 40, 25)

        top = QHBoxLayout()

        back = QPushButton("← Назад")
        back.setObjectName("backBtn")
        back.clicked.connect(self.back_requested.emit)

        top.addWidget(back)
        top.addStretch()
        layout.addLayout(top)

        title = QLabel("Рекомендации")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        self.result = QTextEdit()
        self.result.setReadOnly(True)
        self.result.setText(
            "Рекомендуем обратиться в ближайшее "
            "управление МВД для получения консультации."
        )

        layout.addWidget(self.result)

        self.setLayout(layout)

    def set_result(self, text):
        self.result.setText(text)

    def clear(self):
        self.result.clear()