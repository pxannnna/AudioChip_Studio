# Cirrus Logic Audio Chip Configurator

A professional desktop application for configuring Cirrus Logic CS42L42 Smart Codec audio chips. This tool demonstrates advanced GUI development, hardware-software interaction, and professional software design principles for embedded systems configuration.

## Table of Contents

- [Project Overview](#project-overview)
- [Technical Architecture](#technical-architecture)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [How It Works](#how-it-works)
- [Design Philosophy](#design-philosophy)
- [Installation & Usage](#installation--usage)
- [Code Highlights](#code-highlights)
- [Development Context](#development-context)
- [Future Enhancements](#future-enhancements)

---

## Project Overview

### What This Application Does

The **Cirrus Logic Audio Chip Configurator** is a desktop application that simulates the configuration interface for Cirrus Logic's CS42L42 Smart Codec. It provides a comprehensive GUI for adjusting audio parameters, monitoring register states, and managing chip configuration profiles. The application enables engineers to:

- Configure input gain, output volume, and audio format parameters
- View and understand register-level chip configuration
- Adjust advanced settings including parametric EQ and power management
- Monitor chip status and performance metrics in real-time
- Save and load configuration profiles for different use cases

### Purpose and Use Case

This tool was developed as a demonstration project for the **Cirrus Logic Software Developer Internship** application. It showcases:

- **GUI Development**: Modern desktop application design using PySide6
- **Hardware-Software Interfaces**: Simulation of register-based hardware configuration
- **Systems Programming**: Low-level bit manipulation and register management
- **Professional Software Design**: Clean architecture, separation of concerns, and maintainable code structure

The application serves as both a functional demo and a portfolio piece demonstrating competency in embedded systems software development, GUI frameworks, and professional software engineering practices.

### Target Users

**Primary Users:**
- **Audio Engineering Teams**: Engineers configuring audio codecs for product development
- **Hardware Engineers**: Professionals working with Cirrus Logic audio chips who need to test configurations
- **Software Developers**: Developers integrating audio chips into systems who need to understand register-level operations

**Use Cases:**
- Prototyping audio configurations before hardware integration
- Learning register-level chip configuration
- Testing different audio parameter combinations
- Creating and sharing configuration profiles for different audio setups

---

## Technical Architecture

### Project Structure

```
AudioChip_Studio/
├── main.py                 # Application entry point
├── gui/                    # User interface components
│   ├── main_window.py      # Main window with navigation and layout
│   ├── audio_panel.py      # Audio parameter configuration panel
│   ├── register_panel.py   # Register view and monitoring
│   ├── advanced_panel.py   # Advanced settings (EQ, power management)
│   └── monitor_panel.py    # Real-time chip status monitoring
├── models/                 # Data models and business logic
│   ├── chip_model.py       # CS42L42 chip simulation and register management
│   ├── register_map.py     # Register address definitions and descriptions
│   └── audio_parameters.py # Audio parameter constants and ranges
├── utils/                  # Utility functions and helpers
│   ├── bit_operations.py   # Bit manipulation utilities
│   ├── validation.py       # Input validation functions
│   └── config_manager.py   # Configuration profile save/load
├── assets/                 # UI assets (icons, styles)
├── configs/                # Saved configuration profiles
└── requirements.txt        # Python dependencies
```

### Component Architecture

#### 1. Main Window (`gui/main_window.py`)

The main window orchestrates the entire application:

- **Navigation Sidebar**: Left-side panel with navigation buttons for switching between views
- **Tabbed Content Area**: Main workspace displaying different configuration panels
- **Status Bar**: Real-time information about register modifications and system status
- **Action Buttons**: Apply changes, reset chip, and save profile functionality

**Key Responsibilities:**
- Coordinating between UI panels and the chip model
- Managing application-wide state and event handling
- Applying stylesheets for Cirrus Logic branding

#### 2. Chip Model (`models/chip_model.py`)

The `CS42L42Codec` class simulates the actual audio chip:

```python
class CS42L42Codec:
    """Model for CS42L42 Smart Codec audio chip."""
    
    def __init__(self):
        self.registers: Dict[int, int] = {...}  # Register map
        self.is_dac_enabled = False
        self.is_adc_enabled = False
        self.sample_rate = 48000
```

**Responsibilities:**
- Managing 16 registers (0x00-0x0F) with default values
- Validating register writes (address and value ranges)
- Converting high-level parameters (dB, Hz) to register values
- Maintaining internal state (DAC/ADC enabled status)
- Calculating power consumption estimates

**Register Operations:**
- `write_register(address, value)`: Validates and writes to chip register
- `read_register(address)`: Reads current register value
- `set_input_gain(gain_db)`: Converts dB to register value and updates
- `set_sample_rate(rate_hz)`: Maps sample rate to register configuration

#### 3. Register Management System

The register system provides a complete mapping of the chip's configuration space:

- **Address Space**: 16 registers from 0x00 to 0x0F
- **Register Types**:
  - Control registers (power management, clock configuration)
  - Parameter registers (gain, volume, EQ bands)
  - Status registers (chip state, interrupts)
- **Bit-Level Operations**: Individual bits control specific features (e.g., bit 0 = ADC enable, bit 1 = DAC enable)

#### 4. Bit Manipulation Utilities (`utils/bit_operations.py`)

Provides static methods for register-level bit operations:

```python
class BitOperations:
    @staticmethod
    def set_bit(value: int, bit_position: int) -> int:
        return value | (1 << bit_position)
    
    @staticmethod
    def to_binary_string(value: int, bits: int = 8) -> str:
        # Formats as "XXXX XXXX" (groups of 4)
```

**Operations:**
- `set_bit`, `clear_bit`, `toggle_bit`: Modify individual bits
- `check_bit`: Test if a bit is set
- `extract_bits`: Extract bit fields from values
- `to_binary_string`: Format values for display

#### 5. Configuration Management (`utils/config_manager.py`)

Handles saving and loading configuration profiles:

- **Profile Format**: JSON files storing register states and audio parameters
- **Storage**: Profiles saved in `configs/` directory
- **Versioning**: Timestamped profile names for organization

---

## Key Features

### 1. Audio Parameter Configuration

**Input Configuration:**
- **Microphone Gain**: Adjustable from -12 dB to +30 dB with 0.1 dB resolution
- **High-Pass Filter**: Enable/disable filtering
- **Noise Gate**: Enable/disable noise reduction

**Output Configuration:**
- **Output Volume**: Adjustable from -60 dB to +6 dB
- **Sample Rate**: Selectable from 8 kHz, 16 kHz, 22.05 kHz, 44.1 kHz, 48 kHz, 96 kHz
- **Bit Depth**: Configurable as 16-bit, 24-bit, or 32-bit

**Implementation:**
- Real-time value display as sliders are adjusted
- Automatic conversion from UI values to register format
- Validation ensures values stay within chip specifications

### 2. Register View with Hex/Binary Representation

The register panel provides comprehensive register visibility:

- **Address Column**: Register addresses in hexadecimal (0x00-0x0F)
- **Hex Value Column**: Current register values in hex format
- **Binary Column**: 8-bit binary representation with space-separated groups (e.g., "0110 0100")
- **Description Column**: Human-readable register descriptions
- **Visual Highlighting**: Modified registers highlighted for easy identification

**Register Map:**
- `0x00`: Power Management (DAC/ADC enable bits)
- `0x01`: Sample Rate Control
- `0x02`: Input Gain
- `0x03`: Output Volume
- `0x04-0x07`: Filter and EQ configuration
- `0x08-0x09`: Compression/Limiter thresholds
- `0x0A-0x0D`: Clock, Status, Interrupt, GPIO control
- `0x0E-0x0F`: Reserved/Device ID

### 3. Advanced Settings

**5-Band Parametric EQ:**
- Five independent frequency bands: 60 Hz, 250 Hz, 1 kHz, 4 kHz, 12 kHz
- Adjustable gain from -12 dB to +12 dB per band
- Vertical sliders with real-time value display

**Power Management:**
- Individual enable/disable controls for:
  - DAC (Digital-to-Analog Converter)
  - ADC (Analog-to-Digital Converter)
  - Amplifier
- Real-time power consumption estimate calculation
- Visual feedback showing estimated power usage in milliwatts

### 4. Real-Time Parameter Updates

- **Live Register Updates**: Register table updates immediately when parameters change
- **Status Bar**: Shows count of modified registers and last update time
- **Apply Changes**: Commits UI changes to chip model and updates all displays
- **Reset Functionality**: Restores chip to default state

### 5. Configuration Profiles

- **Save Profiles**: Export current configuration to JSON file
- **Load Profiles**: Restore saved configurations (future enhancement)
- **Profile Metadata**: Includes register states and audio parameters

### 6. Validation and Error Handling

- **Range Validation**: Ensures all parameters stay within chip specifications
- **Register Validation**: Validates register addresses (0x00-0x0F) and values (0-255)
- **Error Messages**: User-friendly error messages in status bar
- **Exception Handling**: Graceful handling of invalid operations

---

## Technology Stack

### Programming Language

**Python 3.10+**
- Modern Python features and type hints
- Excellent library ecosystem
- Cross-platform compatibility

### GUI Framework

**PySide6** (Qt for Python 6)

**Why PySide6?**
- **Modern and Maintained**: Official Qt binding maintained by The Qt Company
- **Better macOS Support**: Resolves platform plugin issues common with PyQt on macOS
- **LGPL License**: More permissive licensing than PyQt for commercial use
- **Active Development**: Regular updates and bug fixes
- **Full Qt 6 Feature Set**: Access to latest Qt 6 features and improvements
- **Native Performance**: C++ backend provides native UI performance

**Comparison with Alternatives:**
- **PyQt5/PyQt6**: Commercial licensing restrictions; platform plugin issues on macOS
- **Tkinter**: Limited styling capabilities, older design patterns
- **wxPython**: Less active development, smaller community

### Other Libraries

**NumPy 1.21.0+**
- **Purpose**: Audio signal processing and mathematical operations (for future enhancements)
- **Current Use**: Placeholder for future audio analysis features (waveform visualization, FFT analysis)
- **Future Applications**: Real-time audio data processing, signal analysis, visualization

### Design Patterns

**Model-View-Controller (MVC) Pattern:**
- **Model**: `CS42L42Codec` class manages chip state and business logic
- **View**: GUI panels display data and accept user input
- **Controller**: `CirrusAudioConfigurator` coordinates between model and views

**Separation of Concerns:**
- UI components isolated in `gui/` package
- Business logic in `models/` package
- Utility functions in `utils/` package

**Observer Pattern:**
- Signal/slot mechanism for event-driven updates
- UI updates triggered by model changes

---

## How It Works

### Simulated Chip Model

The chip model simulates the CS42L42's register-based configuration interface:

```python
# Register initialization with defaults
self.registers = {
    0x00: 0x00,  # Power Management (all disabled)
    0x01: 0x03,  # Sample Rate Control (48 kHz = 0x03)
    0x02: 0x80,  # Input Gain (0 dB = 0x80)
    0x03: 0xC0,  # Output Volume (-6 dB = 0xC0)
    # ... 12 more registers
}
```

**Register Write Process:**
1. User adjusts UI control (slider, checkbox, etc.)
2. UI sends signal to main window
3. Main window calls chip model method (e.g., `set_input_gain()`)
4. Method converts parameter to register value
5. Register is updated via `write_register()`
6. Internal chip state is updated
7. UI is notified and register display updates

### UI-to-Chip Communication Flow

```
User Input → UI Panel → Main Window → Chip Model → Register Update → UI Update
     ↓           ↓           ↓            ↓              ↓              ↓
  Slider    Signal      Handler    set_input_gain()  0x02 = 0x80   Register Table
```

**Example: Setting Input Gain**

1. User moves gain slider to +12 dB
2. `audio_panel.on_gain_changed(120)` called (value in 0.1 dB units)
3. Main window's `apply_changes()` extracts gain value
4. Calls `chip.set_input_gain(12.0)` with dB value
5. Method calculates: `(12.0 + 12) * 6 = 144` (register value)
6. Writes `0x02 = 144` via `write_register(0x02, 144)`
7. Register panel detects change and highlights row

### Bit Manipulation in Register Operations

Register 0x00 (Power Management) uses individual bits for control:

```python
# Enable DAC: Set bit 1
current = self.read_register(0x00)
current |= 0x02  # OR with 0b00000010
self.write_register(0x00, current)

# Enable ADC: Set bit 0
current |= 0x01  # OR with 0b00000001
self.write_register(0x00, current)
```

**Bit Fields:**
- Bit 0: ADC enable
- Bit 1: DAC enable
- Bit 2-7: Reserved/future use

The `_update_chip_state()` method reads register 0x00 and updates internal flags:
```python
power_reg = self.read_register(0x00)
self.is_dac_enabled = bool(power_reg & 0x02)  # Check bit 1
self.is_adc_enabled = bool(power_reg & 0x01)  # Check bit 0
```

### Validation System

**Parameter Validation:**
```python
def set_input_gain(self, gain_db: float) -> int:
    if not (-12 <= gain_db <= 30):
        raise ValueError(f"Input gain must be between -12 and +30 dB")
    # Convert and write...
```

**Register Validation:**
```python
def write_register(self, address: int, value: int) -> bool:
    if address not in self.registers:
        raise ValueError(f"Invalid register address: {address:#04x}")
    if not (0 <= value <= 255):
        raise ValueError(f"Register value must be between 0 and 255")
    # Write register...
```

### Register Address Mapping

| Address | Name | Default | Description |
|---------|------|---------|-------------|
| 0x00 | Power Management | 0x00 | Controls DAC/ADC enable bits |
| 0x01 | Sample Rate Control | 0x03 | Sets audio sample rate (48 kHz) |
| 0x02 | Input Gain | 0x80 | Microphone input gain (0 dB) |
| 0x03 | Output Volume | 0xC0 | Speaker output volume (-6 dB) |
| 0x04 | Filter Configuration | 0x00 | High-pass filter settings |
| 0x05-0x07 | EQ Bands 1-3 | 0x00 | Parametric EQ configuration |
| 0x08 | Compression Threshold | 0x00 | Dynamic range compression |
| 0x09 | Limiter Threshold | 0x00 | Peak limiting |
| 0x0A | Clock Configuration | 0x00 | System clock settings |
| 0x0B | Status Register | 0x00 | Chip status flags |
| 0x0C | Interrupt Enable | 0x00 | Interrupt configuration |
| 0x0D | GPIO Control | 0x00 | General-purpose I/O |
| 0x0E | Reserved | 0x00 | Reserved for future use |
| 0x0F | Device ID | 0x00 | Chip identification |

---

## Design Philosophy

### Cirrus Logic Branding

The application adheres to Cirrus Logic's brand guidelines:

**Color Palette:**
- **Primary Background**: Dark navy/black (#1a1a1a to #2d2d2d) for professional technical appearance
- **Accent Color**: Bright cyan (#00a8e8) for highlights and active states
- **Secondary Accent**: Orange/coral (#ff6b35) for hover states and emphasis
- **Text**: White (#ffffff) on dark backgrounds for high contrast and readability
- **Panels**: Dark gray (#2d2d2d, #3a3a3a) for content areas

**Typography:**
- Modern sans-serif font (Arial) with clear hierarchy
- Bold headings in cyan accent color
- Consistent font sizes (10pt labels, 12pt headers, 16pt values)

### Professional Engineering Tool Aesthetic

**Design Principles:**
- **Clean Layout**: Left sidebar navigation, tabbed main content, bottom status bar
- **Information Density**: All relevant information visible without clutter
- **Consistent Patterns**: Similar controls behave similarly across panels
- **Visual Feedback**: Immediate response to user actions (hover states, value updates)

### UI Control Rationale

**Sliders for Analog Values:**
- Gain, volume, and EQ adjustments are continuous parameters
- Sliders provide intuitive, direct manipulation
- Real-time value display shows exact numeric value
- Tick marks indicate significant increments (6 dB for audio)

**Checkboxes for Boolean States:**
- Enable/disable features are binary choices
- Clear on/off states
- Grouped logically (input features, output features, power management)

**Dropdowns for Enumerated Values:**
- Sample rate and bit depth have discrete options
- Prevents invalid combinations
- Clear labeling of standard audio formats

**Table for Register View:**
- Tabular data structure matches register organization
- Hex and binary columns show low-level representation
- Description column provides context
- Highlighting shows modifications clearly

---

## Installation & Usage

### Prerequisites

- **Python 3.10 or higher**
- **pip** (Python package manager)
- **macOS, Windows, or Linux** (cross-platform)

### Step-by-Step Installation

1. **Clone or download the project:**
   ```bash
   cd AudioChip_Studio
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On macOS/Linux
   # OR
   .venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

   This installs:
   - PySide6 (Qt for Python 6)
   - NumPy (for future audio processing features)

4. **Run the application:**
   ```bash
   python main.py
   ```

### Basic Usage Guide

1. **Configure Audio Parameters:**
   - Select the "Audio Configuration" tab
   - Adjust input gain slider (-12 to +30 dB)
   - Adjust output volume slider (-60 to +6 dB)
   - Select sample rate and bit depth from dropdowns

2. **View Registers:**
   - Select the "Register View" tab
   - Observe register addresses, hex values, binary representation, and descriptions
   - Modified registers are highlighted

3. **Advanced Settings:**
   - Select the "Advanced Settings" tab
   - Adjust 5-band parametric EQ sliders
   - Enable/disable DAC, ADC, or amplifier
   - Monitor power consumption estimate

4. **Apply Changes:**
   - Click "Apply Changes" button to commit UI changes to chip model
   - Observe register table updates
   - Check status bar for confirmation

5. **Save Configuration:**
   - Click "Save Profile" to export current configuration
   - Profile saved to `configs/` directory with timestamp

6. **Reset Chip:**
   - Click "Reset" to restore all defaults
   - All UI controls return to initial state

---

## Code Highlights

### dB to Register Value Conversion

The chip uses linear mapping for gain values:

```python
def set_input_gain(self, gain_db: float) -> int:
    """
    Convert gain in dB to register value.
    Range: -12 dB to +30 dB → Register: 0 to 252
    Formula: (gain_db + 12) * 6
    """
    if not (-12 <= gain_db <= 30):
        raise ValueError(f"Input gain must be between -12 and +30 dB")
    
    reg_value = int((gain_db + 12) * 6)
    reg_value = max(0, min(255, reg_value))  # Clamp to 0-255
    self.write_register(0x02, reg_value)
    return reg_value
```

**Why this formula?**
- -12 dB maps to 0 (minimum register value)
- +30 dB maps to 252 (42 dB range × 6 = 252)
- Provides approximately 0.167 dB per register step

### Sample Rate Mapping

Discrete mapping for supported sample rates:

```python
def set_sample_rate(self, rate_hz: int) -> bool:
    rate_map = {
        8000: 0x00,
        16000: 0x01,
        44100: 0x02,
        48000: 0x03,
        96000: 0x04,
    }
    
    if rate_hz not in rate_map:
        raise ValueError(f"Unsupported sample rate: {rate_hz} Hz")
    
    self.write_register(0x01, rate_map[rate_hz])
    self.sample_rate = rate_hz
    return True
```

### Dependency Management

The chip model maintains dependencies between registers:

**Example: Power Management**
- DAC and ADC must be enabled in register 0x00 before their respective controls take effect
- Power estimate updates automatically when power states change

```python
def enable_dac(self) -> None:
    """Enable DAC by setting bit 1 in power register."""
    current = self.read_register(0x00)
    current |= 0x02  # Set bit 1
    self.write_register(0x00, current)
    self.is_dac_enabled = True
    self._update_chip_state()
```

### Real-Time Register Table Updates

The register panel tracks original values and highlights changes:

```python
def update_register_display(self):
    """Update table with current chip state."""
    for i, address in enumerate(range(0x00, 0x10)):
        value = self.chip_model.read_register(address)
        
        # Update hex and binary columns
        hex_item = QTableWidgetItem(f"0x{value:02X}")
        binary_str = BitOperations.to_binary_string(value)
        
        # Highlight if modified
        original_value = self.original_registers.get(address, 0)
        if value != original_value:
            # Change row background color
            for col in range(4):
                item.setBackground(QColor(60, 60, 80))
```

### Bit Manipulation Examples

**Binary String Formatting:**
```python
def to_binary_string(value: int, bits: int = 8) -> str:
    binary = format(value, f'0{bits}b')
    if bits == 8:
        return f"{binary[:4]} {binary[4:]}"  # "0110 0100"
    return binary
```

**Bit Extraction:**
```python
def extract_bits(value: int, start_bit: int, num_bits: int) -> int:
    """Extract bit field from value."""
    mask = (1 << num_bits) - 1  # Create mask
    return (value >> start_bit) & mask  # Shift and mask
```

---

## Development Context

### Built For

**Cirrus Logic Software Developer Internship Application**

This project was developed to demonstrate technical competency and understanding of:
- Embedded systems software development
- Hardware-software interfaces
- Register-level programming
- Professional GUI development
- Software architecture and design patterns

### Demonstrates

**Technical Skills:**
- **GUI Development**: Modern desktop application using PySide6/Qt
- **Hardware-Software Interfaces**: Register-based chip configuration simulation
- **Systems Programming**: Low-level bit manipulation and register management
- **Software Architecture**: MVC pattern, separation of concerns, modular design
- **Python Development**: Type hints, error handling, clean code practices

**Professional Practices:**
- Code organization and structure
- Documentation and comments
- Error handling and validation
- User experience design
- Branding and visual design

### Author and Date

- **Developer**: Anna Petrusenko
- **Date**: 2024
- **Purpose**: Cirrus Logic Software Developer Internship Application

---

## Future Enhancements

### Potential Features

1. **Waveform Visualization**
   - Real-time audio waveform display
   - Frequency spectrum analyzer (FFT)
   - Audio signal monitoring

2. **Undo/Redo System**
   - Command pattern implementation
   - History stack for configuration changes
   - Keyboard shortcuts (Ctrl+Z, Ctrl+Y)

3. **Multiple Chip Support**
   - Support for other Cirrus Logic codecs (CS42L41, CS42L51, etc.)
   - Chip selection dialog
   - Register map switching

4. **Real Hardware Integration**
   - I2C/SPI communication with actual chips
   - Hardware detection and enumeration
   - Live register reading/writing

5. **Advanced Features**
   - Audio routing matrix visualization
   - Preset library with common configurations
   - Export register map to CSV/JSON
   - Import register dumps from hardware
   - Configuration comparison tool
   - Scripting support for automated configuration

6. **UI Improvements**
   - Dark/light theme toggle
   - Customizable UI layouts
   - Tooltips with register documentation
   - Keyboard navigation
   - Accessibility improvements

7. **Testing and Validation**
   - Unit tests for chip model
   - Integration tests for UI workflows
   - Automated testing suite
   - Configuration validation tests

---

## License

This project is a demonstration application developed for educational and portfolio purposes.

---

## Acknowledgments

- **Cirrus Logic** for chip documentation and brand guidelines
- **Qt Company** for PySide6 framework
- **Python Software Foundation** for Python language
