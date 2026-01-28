import os

class FileDetector:
    """
    Clase encargada de detectar el tipo de archivo y determinar
    la estrategia de comparación (texto vs binario).
    """
    
    TEXT_EXTENSIONS = {'.txt', '.pdf', '.docx', '.py', '.md', '.json', '.xml', '.html', '.css', '.js'}

    @staticmethod
    def is_text_file(file_path: str) -> bool:
        """
        Determina si un archivo debe tratarse como texto basado en su extensión.
        """
        _, ext = os.path.splitext(file_path.lower())
        return ext in FileDetector.TEXT_EXTENSIONS

    @staticmethod
    def get_file_type(file_path: str) -> str:
        """
        Retorna 'text' o 'binary' según el archivo.
        """
        return 'text' if FileDetector.is_text_file(file_path) else 'binary'
