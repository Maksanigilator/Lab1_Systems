from PyQt6.QtWidgets import QApplication, QMainWindow, QTextEdit, QPushButton, QLabel, QVBoxLayout, QWidget, QFileDialog
import sys
import json
from api_utils import summarize1, summarize2, translate1
from config import API_KEY

class CodeCommentApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Генератор комментариев к коду")
        self.setMinimumSize(600, 400)
        layout = QVBoxLayout()

        self.code_input = QTextEdit()
        self.code_input.setFontPointSize(12)
        layout.addWidget(self.code_input)

        load_btn = QPushButton("Загрузить код из файла")
        load_btn.clicked.connect(self.load_file)
        layout.addWidget(load_btn)

        analyze_btn = QPushButton("Генерировать комментарии")
        analyze_btn.clicked.connect(self.analyze)
        layout.addWidget(analyze_btn)

        self.result_label = QLabel("Результаты здесь")
        self.result_label.setWordWrap(True)
        layout.addWidget(self.result_label)

        central = QWidget()
        central.setLayout(layout)
        self.setCentralWidget(central)

    def load_file(self):
        file = QFileDialog.getOpenFileName(self, "Выберите файл кода", "", "Python Files (*.py *.txt)")[0]
        if file:
            with open(file, 'r') as f:
                self.code_input.setText(f.read())

    def analyze(self):
        text = self.code_input.toPlainText().strip()
        if not text:
            self.result_label.setText("Введите или загрузите код!")
            return
        try:
            # API1 (cheapest)
            url1 = "https://cheapest-gpt-ai-summarization.p.rapidapi.com/api/summarize"
            summary1 = summarize1(text, API_KEY, url1)

            # API2 (ts13)
            url2 = "https://text-summarization13.p.rapidapi.com/data"
            #summary2 = summarize2(text, API_KEY, url2, rapidapi_host="text-summarization13.p.rapidapi.com")

            # API3
            url3 ="https://google-translator9.p.rapidapi.com/v2/detect"
            summary3 = translate1(text, API_KEY, url3, rapidapi_host="google-translator9.p.rapidapi.com")

            #self.result_label.setText(f"API1: {summary1}\n\nAPI2: {summary2}\n\nAPI3: {summary3}")
            #self.result_label.setText(f"API3: {summary3}\n\nAPI2: {summary2}")
            self.result_label.setText(f"API1: {summary1}\n\nAPI3: {summary3}")
        except ValueError as e:
            self.result_label.setText(str(e))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CodeCommentApp()
    window.show()
    sys.exit(app.exec())