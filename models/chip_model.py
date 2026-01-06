"""CS42L42 Smart Codec chip model implementation."""

from typing import Dict, Optional


class CS42L42Codec:
    """Model for CS42L42 Smart Codec audio chip."""
    
    def __init__(self):
        """Initialize chip with default register values."""
        self.registers: Dict[int, int] = {
            0x00: 0x00,  # Power Management (default)
            0x01: 0x03,  # Sample Rate Control (48kHz default)
            0x02: 0x80,  # Input Gain (0dB default, 0x80 = 128 = center)
            0x03: 0xC0,  # Output Volume (-6dB default)
            0x04: 0x00,  # Filter Configuration
            0x05: 0x00,  # EQ Band 1
            0x06: 0x00,  # EQ Band 2
            0x07: 0x00,  # EQ Band 3
            0x08: 0x00,  # Compression Threshold
            0x09: 0x00,  # Limiter Threshold
            0x0A: 0x00,  # Clock Configuration
            0x0B: 0x00,  # Status Register
            0x0C: 0x00,  # Interrupt Enable
            0x0D: 0x00,  # GPIO Control
            0x0E: 0x00,  # Reserved
            0x0F: 0x00,  # Device ID
        }
        
        self.is_dac_enabled = False
        self.is_adc_enabled = False
        self.sample_rate = 48000
        
    def write_register(self, address: int, value: int) -> bool:
        """
        Write value to register.
        
        Args:
            address: Register address (0x00 to 0x0F)
            value: Value to write (0-255)
            
        Returns:
            True if successful, False otherwise
        """
        if address not in self.registers:
            raise ValueError(f"Invalid register address: {address:#04x}")
        
        if not (0 <= value <= 255):
            raise ValueError(f"Register value must be between 0 and 255, got {value}")
        
        self.registers[address] = value
        self._update_chip_state()
        return True
    
    def read_register(self, address: int) -> int:
        """
        Read value from register.
        
        Args:
            address: Register address
            
        Returns:
            Register value or 0 if not found
        """
        return self.registers.get(address, 0)
    
    def set_input_gain(self, gain_db: float) -> int:
        """
        Set input gain in dB.
        
        Args:
            gain_db: Gain in dB (-12 to +30)
            
        Returns:
            Register value written
        """
        if not (-12 <= gain_db <= 30):
            raise ValueError(f"Input gain must be between -12 and +30 dB, got {gain_db}")
        
        # Convert dB to register value: (gain_db + 12) * 6
        # This gives us 0-252 range for -12 to +30 dB
        reg_value = int((gain_db + 12) * 6)
        reg_value = max(0, min(255, reg_value))  # Clamp to 0-255
        
        self.write_register(0x02, reg_value)
        return reg_value
    
    def set_sample_rate(self, rate_hz: int) -> bool:
        """
        Set sample rate.
        
        Args:
            rate_hz: Sample rate in Hz (8000, 16000, 44100, 48000, 96000)
            
        Returns:
            True if successful
        """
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
    
    def enable_dac(self) -> None:
        """Enable DAC."""
        current = self.read_register(0x00)
        current |= 0x02  # Set bit 1
        self.write_register(0x00, current)
        self.is_dac_enabled = True
    
    def disable_dac(self) -> None:
        """Disable DAC."""
        current = self.read_register(0x00)
        current &= ~0x02  # Clear bit 1
        self.write_register(0x00, current)
        self.is_dac_enabled = False
    
    def enable_adc(self) -> None:
        """Enable ADC."""
        current = self.read_register(0x00)
        current |= 0x01  # Set bit 0
        self.write_register(0x00, current)
        self.is_adc_enabled = True
    
    def disable_adc(self) -> None:
        """Disable ADC."""
        current = self.read_register(0x00)
        current &= ~0x01  # Clear bit 0
        self.write_register(0x00, current)
        self.is_adc_enabled = False
    
    def _update_chip_state(self) -> None:
        """Update internal state from register values."""
        power_reg = self.read_register(0x00)
        self.is_dac_enabled = bool(power_reg & 0x02)
        self.is_adc_enabled = bool(power_reg & 0x01)
    
    def get_power_estimate(self) -> float:
        """
        Calculate estimated power consumption.
        
        Returns:
            Power in mW
        """
        base_power = 5.0  # Base power in mW
        dac_power = 3.5 if self.is_dac_enabled else 0
        adc_power = 4.2 if self.is_adc_enabled else 0
        amp_power = 2.6 if self.is_dac_enabled else 0
        
        return base_power + dac_power + adc_power + amp_power

