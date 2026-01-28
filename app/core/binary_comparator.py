from app.core.comparator_base import FileComparator
from app.core.result import ComparisonResult
from app.services.hash_service import HashService
import os

class BinaryComparator(FileComparator):
    """
    Comparador de archivos binarios.
    Usa hashes para verificar identidad y lectura por bloques para hallar diferencias.
    """
    
    def compare(self, file1_path: str, file2_path: str, progress_callback: Optional[Callable[[int], None]] = None) -> ComparisonResult:
        # 1. Comparar por hash primero
        if progress_callback:
            progress_callback(10) # 10% al iniciar hash
            
        hash1 = HashService.calculate_sha256(file1_path)
        hash2 = HashService.calculate_sha256(file2_path)
        
        if hash1 == hash2:
            if progress_callback:
                progress_callback(100)
            return ComparisonResult(
                are_identical=True,
                file_type='binary',
                message="Los archivos binarios son idénticos (mismo hash SHA-256)",
                file1_path=file1_path,
                file2_path=file2_path
            )
        
        # 2. Si son diferentes, buscar el primer offset
        size1 = os.path.getsize(file1_path)
        size2 = os.path.getsize(file2_path)
        max_size = max(size1, size2)
        
        offset = 0
        block_size = 16384
        
        with open(file1_path, 'rb') as f1, open(file2_path, 'rb') as f2:
            while True:
                b1 = f1.read(block_size)
                b2 = f2.read(block_size)
                
                if b1 != b2:
                    for i, (byte1, byte2) in enumerate(zip(b1, b2)):
                        if byte1 != byte2:
                            offset += i
                            break
                    else:
                        offset += min(len(b1), len(b2))
                    break
                
                if not b1:
                    break
                
                offset += len(b1)
                
                if progress_callback and max_size > 0:
                    prog = 10 + int((offset / max_size) * 80) # 10-90% para lectura
                    progress_callback(prog)
        
        if progress_callback:
            progress_callback(100)
            
        return ComparisonResult(
            are_identical=False,
            file_type='binary',
            message=f"Los archivos binarios son diferentes. Primera diferencia en el offset: {offset}",
            binary_diff_offset=offset,
            file1_path=file1_path,
            file2_path=file2_path
        )
