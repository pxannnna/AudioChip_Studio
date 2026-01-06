"""Advanced Settings Panel."""

from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QGroupBox,
                             QSlider, QLabel, QCheckBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from models.audio_parameters import (EQ_FREQUENCIES, EQ_GAIN_MIN, EQ_GAIN_MAX,
                                     EQ_GAIN_DEFAULT)


class AdvancedPanel(QWidget):
    """Panel for advanced chip settings."""
    
    def __init__(self, chip_model=None, parent=None):
        """Initialize advanced panel."""
        super().__init__(parent)
        self.chip_model = chip_model
        self.eq_sliders = []
        self.eq_labels = []
        self.init_ui()
    
    def init_ui(self):
        """Create UI components."""
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # 5-Band Parametric EQ Section
        eq_group = QGroupBox("5-Band Parametric EQ")
        eq_layout = QVBoxLayout()
        
        # EQ sliders in horizontal layout
        sliders_layout = QHBoxLayout()
        
        for freq in EQ_FREQUENCIES:
            slider_container = QVBoxLayout()
            
            # Frequency label
            freq_label = QLabel(f"{freq} Hz")
            freq_label.setAlignment(Qt.AlignCenter)
            freq_label.setFont(QFont("Arial", 9))
            slider_container.addWidget(freq_label)
            
            # EQ slider (vertical)
            eq_slider = QSlider(Qt.Vertical)
            eq_slider.setMinimum(int(EQ_GAIN_MIN * 10))  # 0.1 dB steps
            eq_slider.setMaximum(int(EQ_GAIN_MAX * 10))
            eq_slider.setValue(int(EQ_GAIN_DEFAULT * 10))
            eq_slider.setTickPosition(QSlider.TicksBothSides)
            eq_slider.setTickInterval(30)  # Every 3 dB
            eq_slider.setMinimumHeight(200)
            
            slider_container.addWidget(eq_slider, alignment=Qt.AlignCenter)
            
            # Value label
            value_label = QLabel("0.0 dB")
            value_label.setAlignment(Qt.AlignCenter)
            value_label.setProperty("class", "value")
            value_label.setFont(QFont("Arial", 9))
            slider_container.addWidget(value_label)
            
            sliders_layout.addLayout(slider_container)
            
            self.eq_sliders.append(eq_slider)
            self.eq_labels.append(value_label)
            
            # Connect slider to update label
            eq_slider.valueChanged.connect(
                lambda val, lbl=value_label: self.on_eq_changed(val, lbl)
            )
        
        eq_layout.addLayout(sliders_layout)
        eq_group.setLayout(eq_layout)
        layout.addWidget(eq_group)
        
        # Power Management Section
        power_group = QGroupBox("Power Management")
        power_layout = QVBoxLayout()
        
        checkbox_layout = QHBoxLayout()
        self.dac_checkbox = QCheckBox("Enable DAC")
        self.adc_checkbox = QCheckBox("Enable ADC")
        self.amp_checkbox = QCheckBox("Enable Amplifier")
        
        checkbox_layout.addWidget(self.dac_checkbox)
        checkbox_layout.addWidget(self.adc_checkbox)
        checkbox_layout.addWidget(self.amp_checkbox)
        checkbox_layout.addStretch()
        
        power_layout.addLayout(checkbox_layout)
        
        # Power estimate label
        self.power_label = QLabel("Estimated Power: 5.0 mW")
        self.power_label.setProperty("class", "value")
        self.power_label.setFont(QFont("Arial", 11, QFont.Bold))
        power_layout.addWidget(self.power_label)
        
        power_group.setLayout(power_layout)
        layout.addWidget(power_group)
        
        layout.addStretch()
        self.setLayout(layout)
        
        # Connect checkboxes to update power estimate
        self.dac_checkbox.stateChanged.connect(self.update_power_estimate)
        self.adc_checkbox.stateChanged.connect(self.update_power_estimate)
        self.amp_checkbox.stateChanged.connect(self.update_power_estimate)
    
    def on_eq_changed(self, value: int, label: QLabel):
        """Handle EQ slider change."""
        gain_db = value / 10.0
        sign = "+" if gain_db >= 0 else ""
        label.setText(f"{sign}{gain_db:.1f} dB")
    
    def update_power_estimate(self):
        """Update power consumption estimate."""
        if not self.chip_model:
            # Estimate based on checkboxes if no chip model
            base_power = 5.0
            dac_power = 3.5 if self.dac_checkbox.isChecked() else 0
            adc_power = 4.2 if self.adc_checkbox.isChecked() else 0
            amp_power = 2.6 if self.amp_checkbox.isChecked() else 0
            total = base_power + dac_power + adc_power + amp_power
        else:
            total = self.chip_model.get_power_estimate()
        
        self.power_label.setText(f"Estimated Power: {total:.1f} mW")
    
    def reset_eq_sliders(self):
        """Reset all EQ sliders to 0 dB."""
        for slider in self.eq_sliders:
            slider.setValue(int(EQ_GAIN_DEFAULT * 10))
    
    def reset_checkboxes(self):
        """Reset all power management checkboxes."""
        self.dac_checkbox.setChecked(False)
        self.adc_checkbox.setChecked(False)
        self.amp_checkbox.setChecked(False)

