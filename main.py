"""Main entry point for Cirrus Logic Audio Chip Configurator."""

import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QIcon
from gui.main_window import CirrusAudioConfigurator


def main():
    """Main application entry point."""
    app = QApplication(sys.argv)
    app.setStyle("Fusion")  # Use Fusion style for modern appearance
    
    # Create and show main window
    window = CirrusAudioConfigurator()
    window.show()
    
    # Execute application event loop
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

