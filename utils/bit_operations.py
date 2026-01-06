"""Bit manipulation utilities for register operations."""


class BitOperations:
    """Static methods for bit manipulation operations."""
    
    @staticmethod
    def set_bit(value: int, bit_position: int) -> int:
        """
        Set a bit at the given position.
        
        Args:
            value: Original value
            bit_position: Bit position (0-7 for 8-bit)
            
        Returns:
            Value with bit set
        """
        return value | (1 << bit_position)
    
    @staticmethod
    def clear_bit(value: int, bit_position: int) -> int:
        """
        Clear a bit at the given position.
        
        Args:
            value: Original value
            bit_position: Bit position (0-7 for 8-bit)
            
        Returns:
            Value with bit cleared
        """
        return value & ~(1 << bit_position)
    
    @staticmethod
    def toggle_bit(value: int, bit_position: int) -> int:
        """
        Toggle a bit at the given position.
        
        Args:
            value: Original value
            bit_position: Bit position (0-7 for 8-bit)
            
        Returns:
            Value with bit toggled
        """
        return value ^ (1 << bit_position)
    
    @staticmethod
    def check_bit(value: int, bit_position: int) -> bool:
        """
        Check if a bit is set.
        
        Args:
            value: Value to check
            bit_position: Bit position (0-7 for 8-bit)
            
        Returns:
            True if bit is set, False otherwise
        """
        return bool(value & (1 << bit_position))
    
    @staticmethod
    def extract_bits(value: int, start_bit: int, num_bits: int) -> int:
        """
        Extract bits from a value.
        
        Args:
            value: Original value
            start_bit: Starting bit position
            num_bits: Number of bits to extract
            
        Returns:
            Extracted bits value
        """
        mask = (1 << num_bits) - 1
        return (value >> start_bit) & mask
    
    @staticmethod
    def to_binary_string(value: int, bits: int = 8) -> str:
        """
        Convert value to binary string with grouping.
        
        Args:
            value: Value to convert
            bits: Number of bits (default 8)
            
        Returns:
            Binary string formatted as groups of 4 bits
        """
        binary = format(value, f'0{bits}b')
        # Insert space after every 4 bits
        if bits == 8:
            return f"{binary[:4]} {binary[4:]}"
        return binary

