from PySide6.QtWidgets import QWidget, QHBoxLayout, QLineEdit, QPushButton, QFileDialog, QLabel

class FileSelector(QWidget):
    """
    Widget personalizado para seleccionar un archivo.
    Consta de una etiqueta, un campo de texto (lectura) y un botón de búsqueda.
    """
    
    def __init__(self, label_text: str, parent=None):
        super().__init__(parent)
        self.layout = QHBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        
        self.label = QLabel(label_text)
        self.line_edit = QLineEdit()
        self.line_edit.setReadOnly(True)
        self.line_edit.setPlaceholderText("Seleccione un archivo...")
        
        self.btn_browse = QPushButton("Explorar")
        self.btn_browse.clicked.connect(self._browse_file)
        
        self.layout.addWidget(self.label)
        self.layout.addWidget(self.line_edit)
        self.layout.addWidget(self.btn_browse)
        
    def _browse_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Seleccionar archivo", "", "Todos los archivos (*.*)"
        )
        if file_path:
            self.line_edit.setText(file_path)
            
    def get_file_path(self) -> str:
        return self.line_edit.text()
