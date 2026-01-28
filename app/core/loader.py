import os
from app.services.pdf_service import PdfService
from app.services.docx_service import DocxService

class FileLoader:
    """
    Clase encargada de cargar el contenido de los archivos de forma apropiada.
    """
    
    @staticmethod
    def load_as_text(file_path: str) -> str:
        """
        Carga el contenido de un archivo como texto, manejando PDF y DOCX.
        """
        _, ext = os.path.splitext(file_path.lower())
        
        if ext == '.pdf':
            return PdfService.extract_text(file_path)
        elif ext == '.docx':
            return DocxService.extract_text(file_path)
        else:
            # Asumimos archivos de texto plano por defecto (txt, py, etc)
            with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
                return f.read()

    @staticmethod
    def get_binary_iterator(file_path: str, block_size: int = 16384):
        """
        Retorna un generador para leer un archivo en bloques binarios.
        Default: 16KB para ser eficiente en memoria.
        """
        with open(file_path, 'rb') as f:
            while True:
                data = f.read(block_size)
                if not data:
                    break
                yield data
