import hashlib

class HashService:
    """
    Servicio para calcular hashes de archivos.
    Utiliza lectura por bloques para no saturar la memoria con archivos grandes.
    """
    
    @staticmethod
    def calculate_sha256(file_path: str, block_size: int = 65536) -> str:
        """
        Calcula el hash SHA-256 de un archivo.
        
        Args:
            file_path: Ruta absoluta al archivo.
            block_size: Tamaño del bloque de lectura (default 64KB).
            
        Returns:
            String hexadecimal con el hash.
        """
        sha256 = hashlib.sha256()
        try:
            with open(file_path, "rb") as f:
                for block in iter(lambda: f.read(block_size), b""):
                    sha256.update(block)
            return sha256.hexdigest()
        except Exception as e:
            # En una app real, aquí se usaría un logger
            print(f"Error calculando hash: {e}")
            raise
