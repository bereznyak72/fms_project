from PyQt6.QtWidgets import (
    QMainWindow,
    QStackedWidget,
    QMessageBox,
)

from services.questionnaire_service import QuestionnaireService
from ui.questionnaires_pages.questionnaire_roadmap_page import QuestionnaireRoadMapPage
from ui.questionnaires_pages.questionnaire_recommendation_page import QuestionnaireRecommedationPage
from ui.roadmap import RoadmapPage


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "ФМС Программа переселения соотечественников"
        )
        self.resize(680, 520)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #f0f2f5;
            }

            QLabel {
                color: #1a1a2e;
            }

            QPushButton {
                background-color: #4a6fa5;
                color: white;
                padding: 12px 20px;
                border-radius: 8px;
                font-size: 14px;
                font-weight: bold;
                border: none;
            }

            QPushButton:hover {
                background-color: #3d5a80;
            }

            QPushButton#backBtn {
                background-color: #6c757d;
            }

            QPushButton#backBtn:hover {
                background-color: #5a6268;
            }

            QPushButton#primaryBtn {
                background-color: #2ecc71;
            }

            QPushButton#primaryBtn:hover {
                background-color: #27ae60;
            }

            QComboBox, QDateEdit {
                padding: 10px;
                border: 1px solid #ced4da;
                border-radius: 6px;
                background-color: white;
                color: #1a1a2e;
                font-size: 14px;
            }

            QComboBox QAbstractItemView {
                background-color: white;
                color: #1a1a2e;
                selection-background-color: #4a6fa5;
                selection-color: white;
            }

            QTextEdit {
                background-color: white;
                color: #1a1a2e;
                border: 1px solid #ced4da;
                border-radius: 8px;
                padding: 12px;
                font-size: 13px;
            }
        """)

        self.service = QuestionnaireService()

        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.questionnaire_roadmap_page = QuestionnaireRoadMapPage()
        self.questionnaire_recommendation_page = QuestionnaireRecommedationPage()
        self.roadmap_page = RoadmapPage()

        self.stack.addWidget(self.questionnaire_roadmap_page)
        self.stack.addWidget(self.questionnaire_recommendation_page)
        self.stack.addWidget(self.roadmap_page)

        self.questionnaire_roadmap_page.submitted.connect(
            self._handle_submission
        )

        self.questionnaire_recommendation_page.back_requested.connect(
            lambda: self.stack.setCurrentWidget(
                self.questionnaire_roadmap_page
            )
        )

        self.roadmap_page.back_requested.connect(
            lambda: self.stack.setCurrentWidget(
                self.questionnaire_roadmap_page
            )
        )

        self.stack.setCurrentWidget(self.questionnaire_roadmap_page)

    def _handle_submission(self, tags, arrival):
        try:
            result = self.service.create_result(tags, arrival)

            if result.destination == "recommendation":
                self.questionnaire_recommendation_page.set_result(result.text)
                self.stack.setCurrentWidget(self.questionnaire_recommendation_page)

            elif result.destination == "roadmap":
                self.roadmap_page.set_result(result.text)
                self.stack.setCurrentWidget(self.roadmap_page)
        except ValueError as e:
            QMessageBox.warning(self, "Ошибка", str(e))

        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось сформировать карту:\n{e}")