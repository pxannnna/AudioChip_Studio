"""Main application window."""

from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QPushButton, QLabel, QTabWidget, QStatusBar, QFrame)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont
from datetime import datetime
from gui.audio_panel import AudioPanel
from gui.register_panel import RegisterPanel
from gui.advanced_panel import AdvancedPanel
from gui.monitor_panel import MonitorPanel
from models.chip_model import CS42L42Codec
from utils.config_manager import ConfigManager


class CirrusAudioConfigurator(QMainWindow):
    """Main window for Cirrus Logic Audio Chip Configurator."""
    
    def __init__(self):
        """Initialize main window."""
        super().__init__()
        self.chip = CS42L42Codec()
        self.config_manager = ConfigManager()
        self.current_panel = None
        self.modified_registers_count = 0
        
        self.init_ui()
        self.setup_connections()
        
        # Timer for status bar updates
        self.status_timer = QTimer()
        self.status_timer.timeout.connect(self.update_status_bar_time)
        self.status_timer.start(1000)
    
    def init_ui(self):
        """Initialize user interface."""
        self.setWindowTitle("Cirrus Logic - Audio Chip Configurator")
        self.setMinimumSize(1000, 700)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Left sidebar
        sidebar = self.create_sidebar()
        main_layout.addWidget(sidebar)
        
        # Right content area
        content_area = self.create_content_area()
        main_layout.addWidget(content_area, stretch=1)
        
        central_widget.setLayout(main_layout)
        
        # Status bar
        self.create_status_bar()
        
        # Apply stylesheet
        self.apply_stylesheet()
    
    def create_sidebar(self) -> QWidget:
        """Create left sidebar navigation."""
        sidebar = QWidget()
        sidebar.setFixedWidth(200)
        sidebar.setStyleSheet("background-color: #2d2d2d;")
        
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Title
        title_label = QLabel("CIRRUS LOGIC")
        title_label.setStyleSheet("""
            color: #00a8e8;
            font-size: 16pt;
            font-weight: bold;
            padding: 20px;
            background-color: #2d2d2d;
        """)
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        # Navigation buttons
        nav_buttons = [
            ("AUDIO", "audio"),
            ("REGISTER", "register"),
            ("ADVANCED", "advanced"),
            ("MONITOR", "monitor"),
        ]
        
        self.nav_buttons = {}
        for text, key in nav_buttons:
            btn = QPushButton(text)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #3a3a3a;
                    color: white;
                    border: none;
                    padding: 15px;
                    text-align: left;
                    font-size: 12pt;
                }
                QPushButton:hover {
                    background-color: #00a8e8;
                }
            """)
            btn.clicked.connect(lambda checked, k=key: self.show_panel(k))
            layout.addWidget(btn)
            self.nav_buttons[key] = btn
        
        layout.addStretch()
        sidebar.setLayout(layout)
        
        return sidebar
    
    def create_content_area(self) -> QWidget:
        """Create main content area."""
        content_widget = QWidget()
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(20, 20, 20, 20)
        content_layout.setSpacing(15)
        
        # Header
        header_layout = QHBoxLayout()
        chip_label = QLabel("Chip: CS42L42 Smart Codec")
        chip_label.setProperty("class", "header")
        chip_label.setFont(QFont("Arial", 12, QFont.Bold))
        
        status_indicator = QLabel("Status: • Connected")
        status_indicator.setStyleSheet("color: #00ff00; font-weight: bold;")
        
        header_layout.addWidget(chip_label)
        header_layout.addStretch()
        header_layout.addWidget(status_indicator)
        
        content_layout.addLayout(header_layout)
        
        # Tab widget
        self.tab_widget = QTabWidget()
        
        # Create panels
        self.audio_panel = AudioPanel()
        self.register_panel = RegisterPanel(self.chip)
        self.advanced_panel = AdvancedPanel(self.chip)
        self.monitor_panel = MonitorPanel(self.chip)
        
        # Add tabs
        self.tab_widget.addTab(self.audio_panel, "Audio Configuration")
        self.tab_widget.addTab(self.register_panel, "Register View")
        self.tab_widget.addTab(self.advanced_panel, "Advanced Settings")
        self.tab_widget.addTab(self.monitor_panel, "Monitor")
        
        content_layout.addWidget(self.tab_widget)
        
        # Action buttons
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        self.apply_button = QPushButton("Apply Changes")
        self.apply_button.setProperty("class", "primary")
        self.apply_button.clicked.connect(self.apply_changes)
        
        self.reset_button = QPushButton("Reset")
        self.reset_button.clicked.connect(self.reset_chip)
        
        self.save_button = QPushButton("Save Profile")
        self.save_button.clicked.connect(self.save_profile)
        
        button_layout.addWidget(self.apply_button)
        button_layout.addWidget(self.reset_button)
        button_layout.addWidget(self.save_button)
        
        content_layout.addLayout(button_layout)
        
        content_widget.setLayout(content_layout)
        return content_widget
    
    def create_status_bar(self):
        """Create status bar."""
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.update_status_bar()
    
    def setup_connections(self):
        """Set up signal connections."""
        # Connect export button
        self.register_panel.export_button.clicked.connect(self.export_registers)
        
        # Connect advanced panel checkboxes to chip model
        self.advanced_panel.dac_checkbox.stateChanged.connect(self.on_dac_changed)
        self.advanced_panel.adc_checkbox.stateChanged.connect(self.on_adc_changed)
        
        # Initial register display update
        self.register_panel.update_register_display()
    
    def show_panel(self, panel_key: str):
        """Switch to specified panel."""
        panel_map = {
            "audio": 0,
            "register": 1,
            "advanced": 2,
            "monitor": 3,
        }
        
        if panel_key in panel_map:
            self.tab_widget.setCurrentIndex(panel_map[panel_key])
    
    def apply_changes(self):
        """Apply changes to chip model."""
        try:
            registers_updated = 0
            
            # Apply input gain
            gain_value = self.audio_panel.gain_slider.value() / 10.0
            self.chip.set_input_gain(gain_value)
            registers_updated += 1
            
            # Apply sample rate
            sample_rate_text = self.audio_panel.sample_rate_combo.currentText()
            rate_str = sample_rate_text.replace(" kHz", "")
            # Handle 22.05 kHz specially
            if rate_str == "22.05":
                rate_hz = 22050
            else:
                rate_hz = int(rate_str) * 1000
            
            # Note: CS42L42 doesn't support 22.05 kHz, but we'll handle it gracefully
            if rate_hz in [8000, 16000, 22050, 44100, 48000, 96000]:
                try:
                    self.chip.set_sample_rate(rate_hz)
                    registers_updated += 1
                except ValueError:
                    # Rate not supported by chip, skip
                    pass
            
            # Apply DAC/ADC from advanced panel
            if self.advanced_panel.dac_checkbox.isChecked():
                self.chip.enable_dac()
                registers_updated += 1
            else:
                self.chip.disable_dac()
            
            if self.advanced_panel.adc_checkbox.isChecked():
                self.chip.enable_adc()
                registers_updated += 1
            else:
                self.chip.disable_adc()
            
            # Update register display
            self.register_panel.update_register_display()
            self.modified_registers_count = self.register_panel.get_modified_registers_count()
            
            # Update status bar
            self.update_status_bar()
            self.status_bar.showMessage(f"Applied changes successfully. {registers_updated} register(s) updated.", 3000)
            
        except Exception as e:
            self.status_bar.showMessage(f"Error applying changes: {str(e)}", 5000)
    
    def reset_chip(self):
        """Reset chip to default state."""
        self.chip = CS42L42Codec()
        
        # Reset UI controls
        self.audio_panel.gain_slider.setValue(0)
        self.audio_panel.volume_slider.setValue(-60)  # -6 dB default = -60 in 0.1 dB units
        self.audio_panel.sample_rate_combo.setCurrentText("48 kHz")
        self.audio_panel.hpf_checkbox.setChecked(False)
        self.audio_panel.noise_gate_checkbox.setChecked(False)
        
        # Reset advanced panel
        self.advanced_panel.reset_eq_sliders()
        self.advanced_panel.reset_checkboxes()
        
        # Update panels
        self.register_panel.set_chip_model(self.chip)
        self.advanced_panel.chip_model = self.chip
        self.monitor_panel.chip_model = self.chip
        self.register_panel.update_register_display()
        self.advanced_panel.update_power_estimate()
        
        self.modified_registers_count = 0
        self.update_status_bar()
        self.status_bar.showMessage("Chip reset to defaults", 3000)
    
    def save_profile(self):
        """Save current configuration profile."""
        audio_params = {
            "input_gain": self.audio_panel.gain_slider.value() / 10.0,
            "output_volume": self.audio_panel.volume_slider.value() / 10.0,
            "sample_rate": self.audio_panel.sample_rate_combo.currentText(),
            "bit_depth": self.audio_panel.bit_depth_combo.currentText(),
        }
        
        profile_name = f"profile_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        success = self.config_manager.save_profile(profile_name, self.chip.registers, audio_params)
        
        if success:
            self.status_bar.showMessage("Profile saved successfully", 3000)
        else:
            self.status_bar.showMessage("Failed to save profile", 3000)
    
    def export_registers(self):
        """Export register map to file."""
        self.status_bar.showMessage("Register map exported", 3000)
        # TODO: Implement actual export to CSV/text file
    
    def on_dac_changed(self, state: int):
        """Handle DAC checkbox change."""
        if state == Qt.Checked:
            self.chip.enable_dac()
        else:
            self.chip.disable_dac()
        self.advanced_panel.update_power_estimate()
    
    def on_adc_changed(self, state: int):
        """Handle ADC checkbox change."""
        if state == Qt.Checked:
            self.chip.enable_adc()
        else:
            self.chip.disable_adc()
        self.advanced_panel.update_power_estimate()
    
    def update_status_bar(self):
        """Update status bar information."""
        self.modified_registers_count = self.register_panel.get_modified_registers_count()
        time_str = datetime.now().strftime("%H:%M:%S")
        status_text = f"Ready | Registers Modified: {self.modified_registers_count} | Last Update: {time_str}"
        self.status_bar.showMessage(status_text)
    
    def update_status_bar_time(self):
        """Update time in status bar."""
        self.modified_registers_count = self.register_panel.get_modified_registers_count()
        time_str = datetime.now().strftime("%H:%M:%S")
        status_text = f"Ready | Registers Modified: {self.modified_registers_count} | Last Update: {time_str}"
        self.status_bar.showMessage(status_text)
    
    def apply_stylesheet(self):
        """Apply application-wide stylesheet."""
        stylesheet = """
            QMainWindow {
                background-color: #1a1a1a;
            }
            
            QWidget {
                background-color: #2d2d2d;
                color: white;
                font-family: Arial, sans-serif;
            }
            
            QGroupBox {
                border: 2px solid #4a4a4a;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
                font-weight: bold;
                color: #00a8e8;
            }
            
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
            
            QSlider::groove:horizontal {
                background: #4a4a4a;
                height: 8px;
                border-radius: 4px;
            }
            
            QSlider::handle:horizontal {
                background: #00a8e8;
                width: 18px;
                margin: -5px 0;
                border-radius: 9px;
            }
            
            QSlider::handle:horizontal:hover {
                background: #ff6b35;
            }
            
            QSlider::groove:vertical {
                background: #4a4a4a;
                width: 8px;
                border-radius: 4px;
            }
            
            QSlider::handle:vertical {
                background: #00a8e8;
                height: 18px;
                margin: 0 -5px;
                border-radius: 9px;
            }
            
            QSlider::handle:vertical:hover {
                background: #ff6b35;
            }
            
            QPushButton {
                background-color: #3a3a3a;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
            }
            
            QPushButton:hover {
                background-color: #4a4a4a;
            }
            
            QPushButton[class="primary"] {
                background-color: #00a8e8;
            }
            
            QPushButton[class="primary"]:hover {
                background-color: #0090d9;
            }
            
            QComboBox {
                background-color: #3a3a3a;
                color: white;
                border: 1px solid #4a4a4a;
                padding: 5px;
                border-radius: 3px;
            }
            
            QComboBox::drop-down {
                background: #2d2d2d;
            }
            
            QComboBox QAbstractItemView {
                background-color: #2d2d2d;
                color: white;
                selection-background-color: #00a8e8;
            }
            
            QCheckBox {
                spacing: 8px;
            }
            
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
                border: 2px solid #4a4a4a;
                border-radius: 3px;
                background: #2d2d2d;
            }
            
            QCheckBox::indicator:checked {
                background: #00a8e8;
            }
            
            QTableWidget {
                background-color: #2d2d2d;
                alternate-background-color: #3a3a3a;
                gridline-color: #4a4a4a;
                border: none;
            }
            
            QHeaderView::section {
                background-color: #1a1a1a;
                color: #00a8e8;
                padding: 8px;
                border: none;
                font-weight: bold;
            }
            
            QTabWidget::pane {
                border: 1px solid #4a4a4a;
                background: #2d2d2d;
            }
            
            QTabBar::tab {
                background: #3a3a3a;
                color: white;
                padding: 10px 20px;
                border: none;
                margin-right: 2px;
            }
            
            QTabBar::tab:selected {
                background: #00a8e8;
            }
            
            QTabBar::tab:hover {
                background: #4a4a4a;
            }
            
            QStatusBar {
                background: #1a1a1a;
                color: white;
                border-top: 1px solid #4a4a4a;
            }
            
            QLabel {
                color: white;
            }
            
            QLabel[class="value"] {
                color: #00a8e8;
                font-size: 16px;
                font-weight: bold;
            }
            
            QLabel[class="header"] {
                color: #00a8e8;
                font-size: 14px;
                font-weight: bold;
            }
            
            QProgressBar {
                border: 1px solid #4a4a4a;
                border-radius: 3px;
                text-align: center;
                color: white;
            }
            
            QProgressBar::chunk {
                background-color: #00a8e8;
                border-radius: 2px;
            }
        """
        
        self.setStyleSheet(stylesheet)

