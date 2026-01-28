# Comparador de Archivos Pro

Este proyecto es una aplicación de escritorio desarrollada en Python con **PySide6** que permite comparar archivos de texto (incluyendo PDF y DOCX) y archivos binarios de forma eficiente y visual.

## Características

- 🔎 **Detección Automática**: Identifica si el archivo es texto (txt, pdf, docx, etc.) o binario.
- 📂 **Soporte PDF y Word**: Extrae texto de archivos `.pdf` y `.docx` para comparaciones legibles.
- 🎨 **Ayuda Visual con Colores**:
  - **Rojo (-)**: Eliminaciones o cambios respecto al primer archivo.
  - **Verde (+)**: Adiciones o contenido nuevo en el segundo archivo.
  - **Azul (?)**: Indicadores de cambios internos en líneas.
- 🌓 **Vistas Flexibles**:
  - **Vista Unificada**: Diferencias mezcladas en un solo panel.
  - **Vista Dividida (Side-by-Side)**: Archivos comparados uno al lado del otro con scroll sincronizado.
- ⚡ **Multihilo**: El análisis se realiza en segundo plano para mantener la fluidez de la interfaz.
- 📊 **Barra de Progreso**: Visualización en tiempo real del avance del análisis.
- 🛡️ **Eficiencia**: Lectura por bloques (sharding) y hash SHA-256 para archivos binarios de gran tamaño.

## Requisitos

- Python 3.10+
- Dependencias listadas en `requirements.txt`

## Instalación

1. Clona este repositorio:
   ```bash
   git clone https://github.com/tu-usuario/file_compare.git
   cd file_compare
   ```

2. Crea un entorno virtual e instala las dependencias:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # En Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Uso

Ejecuta el script principal:
```bash
python main.py
```

## Arquitectura

El proyecto sigue una estructura modular:
- `app/gui/`: Interfaz gráfica y lógica de visualización.
- `app/core/`: Lógica de comparación y detección de archivos.
- `app/services/`: Servicios externos para PDF, DOCX y hashing.
- `app/utils/`: Constantes y utilidades globales.

## Licencia

Este proyecto está bajo la Licencia MIT.
