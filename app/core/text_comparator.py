import difflib
from app.core.comparator_base import FileComparator
from app.core.result import ComparisonResult
from app.core.loader import FileLoader

class TextComparator(FileComparator):
    """
    Comparador de archivos de texto.
    Usa difflib para generar diferencias línea a línea y calcular similitud.
    """
    
    def compare(self, file1_path: str, file2_path: str, progress_callback: Optional[Callable[[int], None]] = None) -> ComparisonResult:
        if progress_callback:
            progress_callback(10) # Leyendo archivos
            
        text1 = FileLoader.load_as_text(file1_path)
        text2 = FileLoader.load_as_text(file2_path)
        
        if progress_callback:
            progress_callback(30) # Linealizando
            
        lines1 = text1.splitlines(keepends=True)
        lines2 = text2.splitlines(keepends=True)
        
        if progress_callback:
            progress_callback(50) # Iniciando comparación (difflib)
            
        # Generar diferencias
        diff = list(difflib.ndiff(lines1, lines2))
        
        if progress_callback:
            progress_callback(80) # Calculando ratio de similitud
            
        # Calcular porcentaje de similitud
        matcher = difflib.SequenceMatcher(None, text1, text2)
        similarity = matcher.ratio() * 100
        
        are_identical = text1 == text2
        
        if progress_callback:
            progress_callback(100)
            
        return ComparisonResult(
            are_identical=are_identical,
            file_type='text',
            message="Los archivos de texto son idénticos" if are_identical else f"Los archivos de texto difieren ({similarity:.2f}% de similitud)",
            similarity_percentage=similarity,
            differences=diff,
            file1_path=file1_path,
            file2_path=file2_path
        )
