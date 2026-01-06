"""Monitor Panel."""

from PySide6.QtWidgets import (QWidget, QVBoxLayout, QGroupBox, QLabel, QProgressBar)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont
import random


class MonitorPanel(QWidget):
    """Panel for monitoring chip status and performance."""
    
    def __init__(self, chip_model=None, parent=None):
        """Initialize monitor panel."""
        super().__init__(parent)
        self.chip_model = chip_model
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_monitors)
        self.init_ui()
    
    def init_ui(self):
        """Create UI components."""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Status Group
        status_group = QGroupBox("Chip Status")
        status_layout = QVBoxLayout()
        
        self.status_label = QLabel("Status: • Connected")
        self.status_label.setFont(QFont("Arial", 10))
        status_layout.addWidget(self.status_label)
        
        self.temperature_label = QLabel("Temperature: 42.5°C")
        self.temperature_label.setFont(QFont("Arial", 10))
        status_layout.addWidget(self.temperature_label)
        
        self.clock_label = QLabel("Clock: 12.288 MHz")
        self.clock_label.setFont(QFont("Arial", 10))
        status_layout.addWidget(self.clock_label)
        
        status_group.setLayout(status_layout)
        layout.addWidget(status_group)
        
        # Signal Levels Group
        signal_group = QGroupBox("Signal Levels")
        signal_layout = QVBoxLayout()
        
        # Input level
        input_layout = QVBoxLayout()
        input_label = QLabel("Input Level")
        input_label.setFont(QFont("Arial", 9))
        input_layout.addWidget(input_label)
        
        self.input_level_bar = QProgressBar()
        self.input_level_bar.setRange(0, 100)
        self.input_level_bar.setValue(45)
        self.input_level_bar.setFormat("%p%")
        input_layout.addWidget(self.input_level_bar)
        
        signal_layout.addLayout(input_layout)
        
        # Output level
        output_layout = QVBoxLayout()
        output_label = QLabel("Output Level")
        output_label.setFont(QFont("Arial", 9))
        output_layout.addWidget(output_label)
        
        self.output_level_bar = QProgressBar()
        self.output_level_bar.setRange(0, 100)
        self.output_level_bar.setValue(60)
        self.output_level_bar.setFormat("%p%")
        output_layout.addWidget(self.output_level_bar)
        
        signal_layout.addLayout(output_layout)
        
        signal_group.setLayout(signal_layout)
        layout.addWidget(signal_group)
        
        # Performance Group
        perf_group = QGroupBox("Performance")
        perf_layout = QVBoxLayout()
        
        self.cpu_label = QLabel("CPU Usage: 12%")
        self.cpu_label.setFont(QFont("Arial", 10))
        perf_layout.addWidget(self.cpu_label)
        
        self.latency_label = QLabel("Latency: 2.3 ms")
        self.latency_label.setFont(QFont("Arial", 10))
        perf_layout.addWidget(self.latency_label)
        
        perf_group.setLayout(perf_layout)
        layout.addWidget(perf_group)
        
        layout.addStretch()
        self.setLayout(layout)
        
        # Start monitoring timer (update every second)
        self.timer.start(1000)
        self.update_monitors()
    
    def update_monitors(self):
        """Update monitor displays with simulated data."""
        # Simulate some variation in the values
        input_level = 40 + random.randint(-5, 10)
        output_level = 55 + random.randint(-5, 10)
        temp = 40.0 + random.uniform(-2, 5)
        cpu = 10 + random.randint(-3, 5)
        latency = 2.0 + random.uniform(-0.3, 0.5)
        
        self.input_level_bar.setValue(input_level)
        self.output_level_bar.setValue(output_level)
        self.temperature_label.setText(f"Temperature: {temp:.1f}°C")
        self.cpu_label.setText(f"CPU Usage: {cpu}%")
        self.latency_label.setText(f"Latency: {latency:.1f} ms")

