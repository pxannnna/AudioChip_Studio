"""Audio Configuration Panel."""

from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QGroupBox,
                             QSlider, QLabel, QComboBox, QCheckBox, QPushButton)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from models.audio_parameters import (INPUT_GAIN_MIN, INPUT_GAIN_MAX, INPUT_GAIN_DEFAULT,
                                     OUTPUT_VOLUME_MIN, OUTPUT_VOLUME_MAX, OUTPUT_VOLUME_DEFAULT,
                                     SAMPLE_RATES, BIT_DEPTHS)


class AudioPanel(QWidget):
    """Panel for audio input/output configuration."""
    
    def __init__(self, parent=None):
        """Initialize audio panel."""
        super().__init__(parent)
        self.init_ui()
    
    def init_ui(self):
        """Create UI components."""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Input Configuration Section
        input_group = QGroupBox("Input Configuration")
        input_layout = QVBoxLayout()
        
        # Microphone Gain
        gain_layout = QVBoxLayout()
        gain_label = QLabel("Microphone Gain")
        gain_label.setFont(QFont("Arial", 10))
        gain_layout.addWidget(gain_label)
        
        # Gain slider
        self.gain_slider = QSlider(Qt.Horizontal)
        self.gain_slider.setMinimum(int(INPUT_GAIN_MIN * 10))  # Use 0.1 dB steps
        self.gain_slider.setMaximum(int(INPUT_GAIN_MAX * 10))
        self.gain_slider.setValue(int(INPUT_GAIN_DEFAULT * 10))
        self.gain_slider.setTickPosition(QSlider.TicksBelow)
        self.gain_slider.setTickInterval(60)  # Every 6 dB
        
        gain_layout.addWidget(self.gain_slider)
        
        # Gain value display
        self.gain_value_label = QLabel("0 dB")
        self.gain_value_label.setAlignment(Qt.AlignCenter)
        self.gain_value_label.setProperty("class", "value")
        gain_layout.addWidget(self.gain_value_label)
        
        input_layout.addLayout(gain_layout)
        
        # Input checkboxes
        checkbox_layout = QHBoxLayout()
        self.hpf_checkbox = QCheckBox("Enable High-Pass Filter")
        self.noise_gate_checkbox = QCheckBox("Enable Noise Gate")
        checkbox_layout.addWidget(self.hpf_checkbox)
        checkbox_layout.addWidget(self.noise_gate_checkbox)
        checkbox_layout.addStretch()
        
        input_layout.addLayout(checkbox_layout)
        input_group.setLayout(input_layout)
        layout.addWidget(input_group)
        
        # Output Configuration Section
        output_group = QGroupBox("Output Configuration")
        output_layout = QVBoxLayout()
        
        # Output Volume
        volume_layout = QVBoxLayout()
        volume_label = QLabel("Output Volume")
        volume_label.setFont(QFont("Arial", 10))
        volume_layout.addWidget(volume_label)
        
        # Volume slider
        self.volume_slider = QSlider(Qt.Horizontal)
        self.volume_slider.setMinimum(int(OUTPUT_VOLUME_MIN * 10))  # Use 0.1 dB steps
        self.volume_slider.setMaximum(int(OUTPUT_VOLUME_MAX * 10))
        self.volume_slider.setValue(int(OUTPUT_VOLUME_DEFAULT * 10))
        self.volume_slider.setTickPosition(QSlider.TicksBelow)
        self.volume_slider.setTickInterval(60)  # Every 6 dB
        
        volume_layout.addWidget(self.volume_slider)
        
        # Volume value display
        self.volume_value_label = QLabel("-6 dB")
        self.volume_value_label.setAlignment(Qt.AlignCenter)
        self.volume_value_label.setProperty("class", "value")
        volume_layout.addWidget(self.volume_value_label)
        
        output_layout.addLayout(volume_layout)
        
        # Sample Rate and Bit Depth
        format_layout = QHBoxLayout()
        
        sample_rate_layout = QVBoxLayout()
        sample_rate_label = QLabel("Sample Rate")
        sample_rate_label.setFont(QFont("Arial", 10))
        sample_rate_layout.addWidget(sample_rate_label)
        
        self.sample_rate_combo = QComboBox()
        for rate in SAMPLE_RATES:
            if rate < 1000:
                self.sample_rate_combo.addItem(f"{rate} kHz")
            elif rate == 22050:
                self.sample_rate_combo.addItem("22.05 kHz")
            else:
                self.sample_rate_combo.addItem(f"{rate // 1000} kHz")
        self.sample_rate_combo.setCurrentText("48 kHz")
        sample_rate_layout.addWidget(self.sample_rate_combo)
        
        bit_depth_layout = QVBoxLayout()
        bit_depth_label = QLabel("Bit Depth")
        bit_depth_label.setFont(QFont("Arial", 10))
        bit_depth_layout.addWidget(bit_depth_label)
        
        self.bit_depth_combo = QComboBox()
        for depth in BIT_DEPTHS:
            self.bit_depth_combo.addItem(f"{depth}-bit")
        self.bit_depth_combo.setCurrentIndex(1)  # Default to 24-bit
        bit_depth_layout.addWidget(self.bit_depth_combo)
        
        format_layout.addLayout(sample_rate_layout)
        format_layout.addLayout(bit_depth_layout)
        format_layout.addStretch()
        
        output_layout.addLayout(format_layout)
        output_group.setLayout(output_layout)
        layout.addWidget(output_group)
        
        layout.addStretch()
        self.setLayout(layout)
        
        # Connect signals
        self.gain_slider.valueChanged.connect(self.on_gain_changed)
        self.volume_slider.valueChanged.connect(self.on_volume_changed)
    
    def on_gain_changed(self, value: int):
        """Handle gain slider change."""
        gain_db = value / 10.0
        sign = "+" if gain_db >= 0 else ""
        self.gain_value_label.setText(f"{sign}{gain_db:.1f} dB")
    
    def on_volume_changed(self, value: int):
        """Handle volume slider change."""
        volume_db = value / 10.0
        sign = "+" if volume_db >= 0 else ""
        self.volume_value_label.setText(f"{sign}{volume_db:.1f} dB")

