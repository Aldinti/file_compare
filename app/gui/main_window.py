from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QMessageBox, QProgressBar, QComboBox
)
from app.gui.file_selector import FileSelector
from app.gui.result_view import ResultView
from app.gui.worker import CompareWorker
import os

class MainWindow(QMainWindow):
    """
    Ventana principal de la aplicación.
    Coordina la interfaz y la ejecución de la lógica de comparación usando hilos.
    """
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Comparador de Archivos Pro")
        self.resize(1000, 700)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        self.layout = QVBoxLayout(central_widget)
        
        # Barra superior para botones auxiliares y configuración
        top_bar = QHBoxLayout()
        
        # Selector de Vista
        self.combo_view = QComboBox()
        self.combo_view.addItems(["Vista Unificada", "Vista Dividida"])
        self.combo_view.currentIndexChanged.connect(self._on_view_mode_changed)
        top_bar.addWidget(self.combo_view)
        
        # Botón de Ayuda
        self.btn_help = QPushButton("?")
        self.btn_help.setFixedSize(30, 30)
        self.btn_help.setToolTip("Ayuda sobre colores y formatos")
        self.btn_help.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                font-weight: bold;
                border-radius: 15px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        self.btn_help.clicked.connect(self._show_help)
        top_bar.addStretch()
        top_bar.addWidget(self.btn_help)
        self.layout.addLayout(top_bar)
        
        # Selectores
        self.selector_f1 = FileSelector("Archivo 1:")
        self.selector_f2 = FileSelector("Archivo 2:")
        
        # Barra de Progreso
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid grey;
                border-radius: 5px;
                text-align: center;
            }
            QProgressBar::chunk {
                background-color: #3498db;
                width: 20px;
            }
        """)
        
        # Botón Comparar
        self.btn_compare = QPushButton("Comparar Archivos")
        self.btn_compare.setFixedHeight(40)
        self.btn_compare.setStyleSheet("background-color: #2ecc71; color: white; font-weight: bold;")
        self.btn_compare.clicked.connect(self._on_compare_clicked)
        
        # Vista de resultados
        self.result_view = ResultView()
        
        self.layout.addWidget(self.selector_f1)
        self.layout.addWidget(self.selector_f2)
        self.layout.addWidget(self.progress_bar)
        self.layout.addWidget(self.btn_compare)
        self.layout.addWidget(self.result_view)
        
        self.worker = None

    def _on_view_mode_changed(self, index):
        self.result_view.set_view_mode(index)

    def _show_help(self):
        """
        Muestra un diálogo explicativo sobre la ayuda visual y los formatos.
        """
        help_text = """
        <h3>Guía del Comparador de Archivos</h3>
        <p><b>Formatos Soportados:</b></p>
        <ul>
            <li><b>Texto Plano:</b> .txt, .py, .csv, .md, .json, etc.</li>
            <li><b>Documentos:</b> .pdf, .docx (Word)</li>
            <li><b>Binarios:</b> Cualquier otro tipo (comparación por hash y offset).</li>
        </ul>
        <hr>
        <p><b>Ayuda Visual - Colores:</b></p>
        <ul>
            <li><b style='color: #e74c3c;'>Rojo (-):</b> Contenido eliminado o diferente en el Archivo 1.</li>
            <li><b style='color: #27ae60;'>Verde (+):</b> Contenido añadido o nuevo en el Archivo 2.</li>
            <li><b style='color: #3498db;'>Azul (?):</b> Indicadores de cambio interno.</li>
            <li><b style='color: #2c3e50;'>Gris:</b> Contenido idéntico en ambos.</li>
        </ul>
        <p><i>Consejo: Puedes cambiar entre "Vista Unificada" y "Vista Dividida" en el selector superior.</i></p>
        """
        from PySide6.QtCore import Qt
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Ayuda y Soporte")
        msg_box.setTextFormat(Qt.TextFormat.RichText)
        msg_box.setText(help_text)
        msg_box.setIcon(QMessageBox.Icon.Information)
        msg_box.exec()

    def _on_compare_clicked(self):
        p1 = self.selector_f1.get_file_path()
        p2 = self.selector_f2.get_file_path()
        
        if not p1 or not p2:
            QMessageBox.warning(self, "Error", "Por favor seleccione ambos archivos.")
            return
            
        if not os.path.exists(p1) or not os.path.exists(p2):
            QMessageBox.critical(self, "Error", "Uno o ambos archivos no existen.")
            return

        # Preparar UI para el proceso
        self.btn_compare.setEnabled(False)
        self.progress_bar.setValue(0)
        self.progress_bar.setVisible(True)
        self.result_view.lbl_summary.setText("Analizando archivos...")
        
        # Iniciar trabajador
        self.worker = CompareWorker(p1, p2)
        self.worker.progress.connect(self.progress_bar.setValue)
        self.worker.finished.connect(self._on_comparison_finished)
        self.worker.error.connect(self._on_comparison_error)
        self.worker.start()

    def _on_comparison_finished(self, result):
        self.progress_bar.setVisible(False)
        self.btn_compare.setEnabled(True)
        self.result_view.display_result(result)

    def _on_comparison_error(self, message):
        self.progress_bar.setVisible(False)
        self.btn_compare.setEnabled(True)
        QMessageBox.critical(self, "Error", f"Error durante la comparación: {message}")
