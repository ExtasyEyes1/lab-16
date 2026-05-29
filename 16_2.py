# pip install PyQt5
import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout
)
from PyQt5.QtCore import Qt
class BMIApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Калькулятор ИМТ")
        self._build_ui()
    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(8)
        layout.addWidget(QLabel("Рост (см):"))
        self.height_input = QLineEdit("170")
        layout.addWidget(self.height_input)
        layout.addWidget(QLabel("Вес (кг):"))
        self.weight_input = QLineEdit("70")
        layout.addWidget(self.weight_input)
        btn = QPushButton("Рассчитать")
        btn.clicked.connect(self._update)
        layout.addWidget(btn)
        self.result_label = QLabel("")
        self.result_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.result_label)
        self.category_label = QLabel("")
        self.category_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.category_label)
    def _update(self):
        try:
            h = float(self.height_input.text())
            w = float(self.weight_input.text())
        except ValueError:
            self.result_label.setText("Введите корректные числа")
            return
        bmi = w / (h / 100) ** 2
        if bmi < 18.5:
            category = "Дефицит массы"
        elif bmi < 25:
            category = "Норма"
        elif bmi < 30:
            category = "Избыточный вес"
        else:
            category = "Ожирение"
        self.result_label.setText(f"ИМТ: {bmi:.1f}")
        self.category_label.setText(category)
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BMIApp()
    window.show()
    sys.exit(app.exec_())