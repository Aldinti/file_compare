import sys
from PySide6.QtWidgets import QApplication
from app.gui.main_window import MainWindow

def main():
    """
    Punto de entrada de la aplicación.
    Inicializa el bucle de eventos de PySide6 y muestra la ventana principal.
    """
    app = QApplication(sys.argv)
    
    # Estilo básico opcional
    app.setStyle("Fusion")
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
