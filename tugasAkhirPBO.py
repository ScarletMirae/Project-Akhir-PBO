
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QListWidget,
    QMessageBox, QCalendarWidget, QFrame
)

from PyQt5.QtCore import Qt, QTimer, QDateTime, QDate, QLocale
from PyQt5.QtGui import QFont
import sys


class TodoListApp(QMainWindow):
    def __init__(self):
        super().__init__()
        # WINDOW
        self.setWindowTitle("Todo List")
        self.setGeometry(250, 80, 1000, 750)
        # DATA
        self.todo_data = {}
        # CENTRAL WIDGET
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.main_layout = QVBoxLayout()
        self.central_widget.setLayout(self.main_layout)
        # HEADER
        self.header = QLabel("🌸 TODO LIST 🌸")
        self.header.setAlignment(Qt.AlignCenter)
        self.header.setFont(QFont("Segoe UI", 28, QFont.Bold))

        self.header.setStyleSheet("""
            color: #D63384;
            margin-top: 10px;
        """)

        self.sub_header = QLabel("Kelola aktivitas harianmu dengan elegan ✨")
        self.sub_header.setAlignment(Qt.AlignCenter)

        self.sub_header.setStyleSheet("""
            color: #A64D79;
            font-size: 14px;
            margin-bottom: 5px;
        """)

        self.watermark = QLabel("🌸 Made by • ORIGINAL 🌸")
        self.watermark.setAlignment(Qt.AlignCenter)

        self.watermark.setStyleSheet("""
            color: rgba(214, 51, 132, 180);
            font-size: 12px;
            font-style: italic;
            margin-bottom: 10px;
        """)

        self.main_layout.addWidget(self.header)
        self.main_layout.addWidget(self.sub_header)
        self.main_layout.addWidget(self.watermark)

        # =========================
        # CLOCK CARD
        # =========================
        self.clock_card = QFrame()
        self.clock_card.setObjectName("clockCard")

        self.clock_layout = QVBoxLayout()
        self.clock_card.setLayout(self.clock_layout)

        self.clock_label = QLabel()
        self.clock_label.setAlignment(Qt.AlignCenter)
        self.clock_label.setFont(QFont("Consolas", 36, QFont.Bold))

        self.clock_label.setStyleSheet("""
            color: #D63384;
        """)

        self.day_label = QLabel()
        self.day_label.setAlignment(Qt.AlignCenter)
        self.day_label.setFont(QFont("Segoe UI", 12))

        self.day_label.setStyleSheet("""
            color: #A64D79;
        """)

        self.clock_layout.addWidget(self.clock_label)
        self.clock_layout.addWidget(self.day_label)

        self.main_layout.addWidget(self.clock_card)

        # =========================
        # TIMER
        # =========================
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)

        self.update_time()
        self.update_day()

        # =========================
        # MAIN CONTENT
        # =========================
        self.content_layout = QHBoxLayout()

        # =========================
        # LEFT SIDE
        # =========================
        self.left_layout = QVBoxLayout()

        self.calendar = QCalendarWidget()
        self.calendar.clicked.connect(self.update_selected_date)

        self.left_layout.addWidget(self.calendar)

        self.todo_input = QLineEdit()
        self.todo_input.setPlaceholderText("Tulis kegiatanmu di sini...")
        self.todo_input.returnPressed.connect(self.add_todo)

        self.left_layout.addWidget(self.todo_input)

        self.add_button = QPushButton("➕ Tambah Todo")
        self.add_button.clicked.connect(self.add_todo)

        self.left_layout.addWidget(self.add_button)

        # =========================
        # RIGHT SIDE
        # =========================
        self.right_layout = QVBoxLayout()

        self.todo_title = QLabel("📋 Daftar Todo")
        self.todo_title.setFont(QFont("Segoe UI", 18, QFont.Bold))

        self.todo_title.setStyleSheet("""
            color: #C2185B;
        """)

        self.todo_list = QListWidget()

        self.button_layout = QHBoxLayout()

        self.save_button = QPushButton("💾 Simpan")
        self.delete_button = QPushButton("🗑 Hapus")

        self.save_button.clicked.connect(self.save_data)
        self.delete_button.clicked.connect(self.delete_todo)

        self.button_layout.addWidget(self.save_button)
        self.button_layout.addWidget(self.delete_button)

        self.right_layout.addWidget(self.todo_title)
        self.right_layout.addWidget(self.todo_list)
        self.right_layout.addLayout(self.button_layout)

        # =========================
        # ADD TO CONTENT
        # =========================
        self.content_layout.addLayout(self.left_layout, 1)
        self.content_layout.addLayout(self.right_layout, 2)

        self.main_layout.addLayout(self.content_layout)

        # =========================
        # STYLE
        # =========================
        self.setStyleSheet("""

            QWidget {
                background-color: #FFF5FB;
                font-family: Segoe UI;
                color: #4B2142;
                font-size: 14px;
            }

            QLabel {
                background: transparent;
            }

            #clockCard {
                background-color: rgba(255,255,255,0.95);
                border-radius: 24px;
                padding: 20px;
                margin: 10px;
                border: 2px solid #F8C8DC;
            }

            QLineEdit {
                background: white;
                border: 2px solid #F5B7D2;
                border-radius: 16px;
                padding: 14px;
                font-size: 14px;
                color: #5C2A4A;
            }

            QLineEdit:focus {
                border: 2px solid #E84393;
                background-color: #FFF0F8;
            }

            QPushButton {
                background-color: #E84393;
                color: white;
                border: none;
                padding: 14px;
                border-radius: 16px;
                font-weight: bold;
                font-size: 14px;
            }

            QPushButton:hover {
                background-color: #D63384;
            }

            QListWidget {
                background-color: rgba(255,255,255,0.95);
                border-radius: 18px;
                padding: 12px;
                border: 2px solid #F8D7E8;
            }

            QListWidget::item {
                padding: 14px;
                border-bottom: 1px solid #FFE4F2;
            }

            QListWidget::item:selected {
                background-color: #FFD6EC;
                color: #4B2142;
                border-radius: 10px;
            }

            QCalendarWidget QWidget {
                alternate-background-color: #FFF7FC;
            }

            QCalendarWidget QToolButton {
                color: #C2185B;
                font-size: 16px;
                font-weight: bold;
            }

            QCalendarWidget QMenu {
                background-color: white;
            }

            QCalendarWidget QSpinBox {
                color: #5C2A4A;
                font-size: 14px;
            }

            QCalendarWidget QAbstractItemView:enabled {
                background-color: white;
                color: #5C2A4A;
                selection-background-color: #F8BBD0;
                selection-color: #4B2142;
            }

        """)

        # =========================
        # LOAD DATA
        # =========================
        self.load_data()

    # =========================
    # UPDATE TIME
    # =========================
    def update_time(self):
        current_time = QDateTime.currentDateTime().toString("hh:mm:ss")
        self.clock_label.setText(current_time)

    # =========================
    # UPDATE DAY
    # =========================
    def update_day(self):
        current_day = QDate.currentDate()
        locale = QLocale()
        formatted_date = locale.toString(current_day, "dddd, dd MMMM yyyy")
        self.day_label.setText(formatted_date)

    # =========================
    # ADD TODO
    # =========================
    def add_todo(self):
        todo = self.todo_input.text().strip()

        if not todo:
            self.show_message("Peringatan", "Todo tidak boleh kosong!")
            return

        selected_date = self.calendar.selectedDate()
        date_str = selected_date.toString(Qt.ISODate)

        if date_str not in self.todo_data:
            self.todo_data[date_str] = []

        self.todo_data[date_str].append(todo)

        self.todo_list.addItem(f"🌸 {todo}")

        self.todo_input.clear()

        self.show_message("Berhasil", "Todo berhasil ditambahkan.")

    # =========================
    # DELETE TODO
    # =========================
    def delete_todo(self):
        selected_item = self.todo_list.currentItem()

        if not selected_item:
            self.show_message("Peringatan", "Pilih todo terlebih dahulu!")
            return

        result = QMessageBox.question(
            self,
            "Konfirmasi",
            "Yakin ingin menghapus todo ini?",
            QMessageBox.Yes | QMessageBox.No
        )

        if result == QMessageBox.Yes:
            selected_date = self.calendar.selectedDate()
            date_str = selected_date.toString(Qt.ISODate)

            todo_text = selected_item.text().replace("🌸 ", "")

            self.todo_data[date_str].remove(todo_text)

            self.todo_list.takeItem(self.todo_list.row(selected_item))

            self.show_message("Berhasil", "Todo berhasil dihapus.")

    # =========================
    # SAVE DATA
    # =========================
    def save_data(self):
        with open("data.txt", "w") as file:
            for date, todos in self.todo_data.items():
                for todo in todos:
                    file.write(f"{date};{todo}\n")

        self.show_message("Berhasil", "Data berhasil disimpan.")

    # =========================
    # LOAD DATA
    # =========================
    def load_data(self):
        try:
            with open("data.txt", "r") as file:
                for line in file.readlines():
                    date, todo = line.strip().split(";")

                    if date not in self.todo_data:
                        self.todo_data[date] = []

                    self.todo_data[date].append(todo)

            self.update_selected_date()

        except FileNotFoundError:
            pass

    # =========================
    # UPDATE SELECTED DATE
    # =========================
    def update_selected_date(self):
        self.todo_list.clear()

        selected_date = self.calendar.selectedDate()
        date_str = selected_date.toString(Qt.ISODate)

        if date_str in self.todo_data:
            for todo in self.todo_data[date_str]:
                self.todo_list.addItem(f"🌸 {todo}")

    # =========================
    # MESSAGE BOX
    # =========================
    def show_message(self, title, message):
        msg = QMessageBox()
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.setIcon(QMessageBox.Information)
        msg.exec_()


# =========================
# RUN APP
# =========================
app = QApplication(sys.argv)

window = TodoListApp()
window.show()

sys.exit(app.exec_())

