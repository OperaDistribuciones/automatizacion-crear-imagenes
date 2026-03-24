"""
annotate_image.py
-----------------
Agrega etiquetas de texto con fondo de color a una imagen,
similar a las notas de la imagen de WhatsApp.

Instalación:
    pip install pillow

Uso básico:
    python annotate_image.py

O importa la función add_labels() en tu propio script.
"""

from PIL import Image, ImageDraw, ImageFont
from pathlib import Path


# ──────────────────────────────────────────────
# CONFIGURACIÓN DE ETIQUETAS
# Cada etiqueta tiene: texto, posición (x, y),
# color de fondo y color de texto.
# ──────────────────────────────────────────────
LABELS = [
    {
        "text": "L18/11mm",
        "position": (50, 40),          # (x, y) desde la esquina superior izquierda
        "bg_color": "#000000",          # negro
        "text_color": "#FFFFFF",        # blanco
        "border_radius": 16,
    },
    {
        "text": "1万个",
        "position": (50, 110),
        "bg_color": "#28A745",          # verde
        "text_color": "#FFFFFF",
        "border_radius": 16,
    },
    {
        "text": "古铜色",
        "position": (50, 180),
        "bg_color": "#FFFFFF",          # blanco
        "text_color": "#000000",
        "border_radius": 16,
    },
    {
        "text": "凹的 logo",
        "position": (50, 450),
        "bg_color": "#17A2B8",          # azul claro
        "text_color": "#FFFFFF",
        "border_radius": 16,
    },
]

# ──────────────────────────────────────────────
# FUNCIÓN PRINCIPAL
# ──────────────────────────────────────────────

def add_labels(
    input_path: str,
    output_path: str,
    labels: list[dict],
    font_size: int = 36,
    padding: int = 18,
    font_path: str | None = None,
):
    """
    Abre la imagen en input_path, dibuja las etiquetas y guarda en output_path.

    Parámetros
    ----------
    input_path  : ruta de la imagen original
    output_path : ruta donde se guarda la imagen anotada
    labels      : lista de dicts con keys: text, position, bg_color, text_color, border_radius
    font_size   : tamaño de fuente en píxeles
    padding     : espacio interior de cada etiqueta
    font_path   : ruta a un archivo .ttf/.otf; si es None usa la fuente por defecto de Pillow
    """
    img = Image.open(input_path).convert("RGBA")
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    # Cargar fuente
    try:
        font = ImageFont.truetype(font_path or "", font_size)
    except Exception:
        # Fuente por defecto (sin TrueType)
        font = ImageFont.load_default()
        print("⚠️  No se encontró fuente TrueType; usando fuente por defecto (sin bold).")
        print("   Instala una fuente como: sudo apt install fonts-noto-cjk")
        print("   Luego pasa font_path='/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'")

    for label in labels:
        text = label["text"]
        x, y = label["position"]
        bg = label.get("bg_color", "#000000")
        fg = label.get("text_color", "#FFFFFF")
        radius = label.get("border_radius", 12)

        # Calcular tamaño del texto
        bbox = draw.textbbox((0, 0), text, font=font)
        text_w = bbox[2] - bbox[0]
        text_h = bbox[3] - bbox[1]

        # Rectángulo con bordes redondeados
        rect = [
            x,
            y,
            x + text_w + padding * 2,
            y + text_h + padding * 2,
        ]
        draw.rounded_rectangle(rect, radius=radius, fill=bg)

        # Texto centrado dentro del rectángulo
        draw.text(
            (x + padding - bbox[0], y + padding - bbox[1]),
            text,
            font=font,
            fill=fg,
        )

    # Combinar capas y guardar
    result = Image.alpha_composite(img, overlay).convert("RGB")
    result.save(output_path, quality=95)
    print(f"✅ Imagen guardada en: {output_path}")


# ──────────────────────────────────────────────
# PUNTO DE ENTRADA
# ──────────────────────────────────────────────

if __name__ == "__main__":
    INPUT  = "imagen_original.jpg"   # ← cambia esto
    OUTPUT = "imagen_anotada.jpg"

    # Verifica que el archivo exista
    if not Path(INPUT).exists():
        print(f"❌ No se encontró '{INPUT}'. Cambia la variable INPUT en el script.")
    else:
        add_labels(
            input_path=INPUT,
            output_path=OUTPUT,
            labels=LABELS,
            font_size=36,
            padding=18,
            # font_path="/ruta/a/fuente.ttf",   # descomenta si tienes fuente CJK
        )