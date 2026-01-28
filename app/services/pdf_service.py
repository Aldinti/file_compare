from pypdf import PdfReader

class PdfService:
    """
    Servicio para la extracción de texto de archivos PDF.
    Encapsula la dependencia de pypdf.
    """
    
    @staticmethod
    def extract_text(file_path: str) -> str:
        """
        Extrae todo el texto de un archivo PDF.
        
        Args:
            file_path: Ruta al archivo PDF.
            
        Returns:
            Texto extraído.
        """
        text = []
        try:
            reader = PdfReader(file_path)
            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text.append(extracted)
            return "\n".join(text)
        except Exception as e:
            print(f"Error extrayendo texto de PDF: {e}")
            raise
