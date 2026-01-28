from abc import ABC, abstractmethod
from typing import Callable, Optional
from app.core.result import ComparisonResult

class FileComparator(ABC):
    """
    Clase base abstracta para todas las estrategias de comparación.
    Define el contrato que deben seguir los comparadores de texto y binarios.
    """
    
    @abstractmethod
    def compare(self, file1_path: str, file2_path: str, progress_callback: Optional[Callable[[int], None]] = None) -> ComparisonResult:
        """
        Realiza la comparación entre dos archivos.
        
        Args:
            file1_path: Ruta al primer archivo.
            file2_path: Ruta al segundo archivo.
            progress_callback: Función que recibe un entero (0-100) con el avance.
            
        Returns:
            Un objeto ComparisonResult con los hallazgos.
        """
        pass
