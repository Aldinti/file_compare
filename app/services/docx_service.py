import docx

class DocxService:
    """
    Servicio para la extracción de texto de archivos DOCX.
    Encapsula la dependencia de python-docx.
    """
    
    @staticmethod
    def extract_text(file_path: str) -> str:
        """
        Extrae todo el texto de un archivo DOCX.
        
        Args:
            file_path: Ruta al archivo DOCX.
            
        Returns:
            Texto extraído.
        """
        try:
            doc = docx.Document(file_path)
            full_text = []
            for para in doc.paragraphs:
                full_text.append(para.text)
            return "\n".join(full_text)
        except Exception as e:
            print(f"Error extrayendo texto de DOCX: {e}")
            raise
