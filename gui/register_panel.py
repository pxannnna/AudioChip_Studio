"""Register View Panel."""

from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTableWidget,
                             QTableWidgetItem, QPushButton, QHeaderView)
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from models.register_map import REGISTER_DESCRIPTIONS
from utils.bit_operations import BitOperations


class RegisterPanel(QWidget):
    """Panel for viewing and editing chip registers."""
    
    def __init__(self, chip_model=None, parent=None):
        """Initialize register panel."""
        super().__init__(parent)
        self.chip_model = chip_model
        self.original_registers = {}
        self.init_ui()
    
    def init_ui(self):
        """Create UI components."""
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Register table
        self.register_table = QTableWidget()
        self.register_table.setColumnCount(4)
        self.register_table.setHorizontalHeaderLabels(["Address", "Hex Value", "Binary", "Description"])
        
        # Set column widths
        header = self.register_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.Stretch)
        
        self.register_table.setAlternatingRowColors(True)
        self.register_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.register_table.setEditTriggers(QTableWidget.NoEditTriggers)
        
        layout.addWidget(self.register_table)
        
        # Export button
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        self.export_button = QPushButton("Export Register Map")
        button_layout.addWidget(self.export_button)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
    
    def set_chip_model(self, chip_model):
        """Set the chip model and initialize original registers."""
        self.chip_model = chip_model
        if chip_model:
            self.original_registers = chip_model.registers.copy()
    
    def update_register_display(self):
        """Update the register table with current chip state."""
        if not self.chip_model:
            return
        
        # Store original values if not set
        if not self.original_registers:
            self.original_registers = self.chip_model.registers.copy()
        
        self.register_table.setRowCount(16)
        
        for i, address in enumerate(range(0x00, 0x10)):
            # Address column
            addr_item = QTableWidgetItem(f"0x{address:02X}")
            addr_item.setTextAlignment(Qt.AlignCenter)
            self.register_table.setItem(i, 0, addr_item)
            
            # Hex value column
            value = self.chip_model.read_register(address)
            hex_item = QTableWidgetItem(f"0x{value:02X}")
            hex_item.setTextAlignment(Qt.AlignCenter)
            self.register_table.setItem(i, 1, hex_item)
            
            # Binary column
            binary_str = BitOperations.to_binary_string(value)
            binary_item = QTableWidgetItem(binary_str)
            binary_item.setTextAlignment(Qt.AlignCenter)
            self.register_table.setItem(i, 2, binary_item)
            
            # Description column
            desc = REGISTER_DESCRIPTIONS.get(address, "Unknown")
            desc_item = QTableWidgetItem(desc)
            self.register_table.setItem(i, 3, desc_item)
            
            # Highlight modified registers
            original_value = self.original_registers.get(address, 0)
            if value != original_value:
                for col in range(4):
                    item = self.register_table.item(i, col)
                    if item:
                        item.setBackground(QColor(60, 60, 80))  # Lighter shade for modified
        
        self.register_table.resizeColumnsToContents()
    
    def get_modified_registers_count(self) -> int:
        """Get count of modified registers."""
        if not self.chip_model:
            return 0
        
        count = 0
        for address in range(0x00, 0x10):
            current = self.chip_model.read_register(address)
            original = self.original_registers.get(address, 0)
            if current != original:
                count += 1
        
        return count

