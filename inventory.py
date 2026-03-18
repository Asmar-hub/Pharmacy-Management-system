from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel

class InventoryWidget(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Medicine Inventory Module"))
        # Add inventory management functionality here
        self.setLayout(layout)