from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class ComparisonResult:
    """
    Objeto de dominio que representa el resultado de una comparación.
    Encapsula toda la información necesaria para la GUI.
    """
    are_identical: bool
    file_type: str  # 'text' o 'binary'
    message: str
    similarity_percentage: float = 0.0
    differences: List[str] = field(default_factory=list)
    binary_diff_offset: Optional[int] = None
    file1_path: str = ""
    file2_path: str = ""
