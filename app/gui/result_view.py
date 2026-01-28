from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QTextEdit, QLabel, QStackedWidget
from app.core.result import ComparisonResult
import html

class ResultView(QWidget):
    """
    Widget para mostrar los resultados de la comparación con colores.
    Soporta vista unificada y vista en dos columnas (lado a lado).
    """
    
    UNIFIED = 0
    SIDE_BY_SIDE = 1
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.layout = QVBoxLayout(self)
        self.view_mode = self.UNIFIED
        
        self.lbl_summary = QLabel("Esperando comparación...")
        self.lbl_summary.setStyleSheet("font-weight: bold; font-size: 14px;")
        
        # Stacked widget para alternar entre vistas
        self.stack = QStackedWidget()
        
        # Vista Unificada
        self.txt_unified = QTextEdit()
        self.txt_unified.setReadOnly(True)
        self.txt_unified.setStyleSheet("font-family: 'Consolas', 'Monaco', monospace; font-size: 12px;")
        
        # Vista Lado a Lado
        self.side_widget = QWidget()
        self.side_layout = QHBoxLayout(self.side_widget)
        self.side_layout.setContentsMargins(0, 0, 0, 0)
        
        self.txt_left = QTextEdit()
        self.txt_left.setReadOnly(True)
        self.txt_left.setStyleSheet("font-family: 'Consolas', 'Monaco', monospace; font-size: 11px; background-color: #fdfdfd;")
        
        self.txt_right = QTextEdit()
        self.txt_right.setReadOnly(True)
        self.txt_right.setStyleSheet("font-family: 'Consolas', 'Monaco', monospace; font-size: 11px; background-color: #fdfdfd;")
        
        self.side_layout.addWidget(self.txt_left)
        self.side_layout.addWidget(self.txt_right)
        
        self.stack.addWidget(self.txt_unified)
        self.stack.addWidget(self.side_widget)
        
        self.layout.addWidget(self.lbl_summary)
        self.layout.addWidget(self.stack)
        
        # Sincronizar scroll (opcional pero profesional)
        self.txt_left.verticalScrollBar().valueChanged.connect(
            self.txt_right.verticalScrollBar().setValue
        )
        self.txt_right.verticalScrollBar().valueChanged.connect(
            self.txt_left.verticalScrollBar().setValue
        )
        
        self._last_result = None

    def set_view_mode(self, mode: int):
        self.view_mode = mode
        self.stack.setCurrentIndex(mode)
        if self._last_result:
            self.display_result(self._last_result)

    def display_result(self, result: ComparisonResult):
        self._last_result = result
        self.lbl_summary.setText(result.message)
        
        if result.file_type == 'text':
            if self.view_mode == self.UNIFIED:
                self._display_unified(result)
            else:
                self._display_side_by_side(result)
        else:
            self._display_binary(result)

    def _display_unified(self, result):
        html_content = ["<div style='white-space: pre;'>"]
        for line in result.differences:
            escaped = html.escape(line)
            if escaped.startswith("-"):
                html_content.append(f"<span style='color: #e74c3c;'>{escaped}</span>")
            elif escaped.startswith("+"):
                html_content.append(f"<span style='color: #27ae60;'>{escaped}</span>")
            elif escaped.startswith("?"):
                html_content.append(f"<span style='color: #3498db; font-style: italic;'>{escaped}</span>")
            else:
                html_content.append(f"<span style='color: #2c3e50;'>{escaped}</span>")
        html_content.append("</div>")
        self.txt_unified.setHtml("".join(html_content))
        self.stack.setCurrentIndex(self.UNIFIED)

    def _display_side_by_side(self, result):
        left_lines = []
        right_lines = []
        
        # Reconstruir los dos archivos alineados a partir del diff de difflib
        # Nota: difflib.ndiff da un diff unificado que podemos procesar
        idx = 0
        while idx < len(result.differences):
            line = result.differences[idx]
            escaped = html.escape(line[2:]) # Quitar prefijo y espacio
            prefix = line[0]
            
            if prefix == ' ': # Línea igual en ambos
                left_lines.append(f"<div style='color: #2c3e50;'>{escaped}</div>")
                right_lines.append(f"<div style='color: #2c3e50;'>{escaped}</div>")
            elif prefix == '-': # Solo en el archivo 1 (izq)
                left_lines.append(f"<div style='background-color: #ffdce0; color: #e74c3c;'>{escaped}</div>")
                # Si la siguiente línea es un '+', intentamos alinear (no es perfecto con ndiff pero funcional)
                if idx + 1 < len(result.differences) and result.differences[idx+1].startswith('+'):
                    plus_line = html.escape(result.differences[idx+1][2:])
                    right_lines.append(f"<div style='background-color: #e6ffed; color: #27ae60;'>{plus_line}</div>")
                    idx += 1
                else:
                    right_lines.append("<div style='background-color: #f1f1f1;'>&nbsp;</div>")
            elif prefix == '+': # Solo en el archivo 2 (der)
                left_lines.append("<div style='background-color: #f1f1f1;'>&nbsp;</div>")
                right_lines.append(f"<div style='background-color: #e6ffed; color: #27ae60;'>{escaped}</div>")
            
            idx += 1

        self.txt_left.setHtml("".join(left_lines))
        self.txt_right.setHtml("".join(right_lines))
        self.stack.setCurrentIndex(self.SIDE_BY_SIDE)

    def _display_binary(self, result):
        status_color = "#27ae60" if result.are_identical else "#e74c3c"
        binary_html = f"""
        <div style='font-family: sans-serif;'>
            <p style='color: {status_color}; font-weight: bold;'>
                {'Archivos idénticos' if result.are_identical else 'Archivos diferentes'}
            </p>
        """
        if not result.are_identical:
            binary_html += f"""
            <p>Se encontró una discrepancia en el <b>offset: <span style='color: #e74c3c;'>{result.binary_diff_offset}</span></b></p>
            <p><b>Archivo 1:</b> {result.file1_path}</p>
            <p><b>Archivo 2:</b> {result.file2_path}</p>
            """
        else:
            binary_html += "<p>Hash SHA-256 verificado correctamente.</p>"
        
        binary_html += "</div>"
        self.txt_unified.setHtml(binary_html)
        self.stack.setCurrentIndex(self.UNIFIED)
