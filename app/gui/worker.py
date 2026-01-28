from PySide6.QtCore import QThread, Signal
from app.core.file_detector import FileDetector
from app.core.text_comparator import TextComparator
from app.core.binary_comparator import BinaryComparator
from app.core.result import ComparisonResult

class CompareWorker(QThread):
    """
    Trabajador que ejecuta la comparación en un hilo separado.
    Emite señales de progreso y el resultado final.
    """
    progress = Signal(int)
    finished = Signal(ComparisonResult)
    error = Signal(str)

    def __init__(self, file1_path: str, file2_path: str):
        super().__init__()
        self.file1_path = file1_path
        self.file2_path = file2_path

    def run(self):
        try:
            # Detectar tipo de archivo
            file_type = FileDetector.get_file_type(self.file1_path)
            
            if file_type == 'text':
                comparator = TextComparator()
            else:
                comparator = BinaryComparator()
            
            # Ejecutar comparación con callback de progreso
            result = comparator.compare(
                self.file1_path, 
                self.file2_path, 
                progress_callback=self.progress.emit
            )
            
            self.finished.emit(result)
        except Exception as e:
            self.error.emit(str(e))
