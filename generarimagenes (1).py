"""
Generador de imágenes para consultoriaseosevilla.es
Ejecutar: python3 generar-imagenes.py
Requiere: pip install openai requests
"""

import os
import requests
from openai import OpenAI
from pathlib import Path

API_KEY = os.environ.get("OPENAI_API_KEY", "TU_CLAVE_AQUI")
client = OpenAI(api_key=API_KEY)

OUTPUT_DIR = Path("assets/generated")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

IMAGENES = [
    {
        "nombre": "hero-bg.jpg",
        "size": "1792x1024",
        "quality": "hd",
        "prompt": (
            "Professional SEO digital marketing agency hero background. "
            "Deep dark navy blue (#0f172a) base. Subtle warm orange-red radial glow on upper right. "
            "Abstract floating data cards showing Google search results, rising position numbers (1, 2, 3), "
            "upward trending graph lines in orange. Minimal glowing grid lines. "
            "Futuristic but clean corporate aesthetic. No text. No people. "
            "Cinematic wide landscape, ultra high quality."
        ),
    },
    {
        "nombre": "seo-local-sevilla.jpg",
        "size": "1024x1024",
        "quality": "hd",
        "prompt": (
            "Professional digital illustration for local SEO service in Seville Spain. "
            "Isometric view of Seville cityscape with the Giralda tower, "
            "floating Google Maps pin above the city with 5 stars, "
            "glowing map radius circle around it, upward arrows and position #1 badge. "
            "Orange and navy blue color palette. Clean modern flat-ish 3D style. "
            "No text. High quality."
        ),
    },
    {
        "nombre": "seo-ecommerce.jpg",
        "size": "1024x1024",
        "quality": "hd",
        "prompt": (
            "Professional digital illustration for ecommerce SEO service. "
            "Isometric online store with shopping cart, product cards floating upward, "
            "rising traffic graph, Google search result showing position 1, "
            "conversion funnel with upward arrow. Orange and deep blue color palette. "
            "Clean modern 3D isometric style. No text. High quality."
        ),
    },
    {
        "nombre": "auditoria-seo.jpg",
        "size": "1024x1024",
        "quality": "hd",
        "prompt": (
            "Professional digital illustration for SEO audit service. "
            "Magnifying glass over a website layout with technical checklist items glowing green. "
            "Speed meter, broken link indicators turning to green checkmarks, "
            "schema code blocks, performance score rising to 100. "
            "Orange and navy blue palette. Clean modern flat 3D style. No text. High quality."
        ),
    },
    {
        "nombre": "geo-ia-identidad.jpg",
        "size": "1024x1024",
        "quality": "hd",
        "prompt": (
            "Professional digital illustration for AI brand identity and GEO service. "
            "Central glowing brain connected to ChatGPT, Claude, Google Gemini AI assistant bubbles. "
            "Brand name appearing in AI chat response with verified checkmark. "
            "Neural network lines, entity recognition nodes glowing. "
            "Futuristic purple-orange gradient with navy base. Clean modern tech style. No text. High quality."
        ),
    },
    {
        "nombre": "equipo-profesional.jpg",
        "size": "1024x1024",
        "quality": "hd",
        "prompt": (
            "Professional male SEO digital marketing consultant, Spanish appearance, "
            "mid 30s, friendly confident smile, wearing smart casual navy shirt. "
            "Sitting at modern desk with dual monitors showing analytics dashboards and Google Search Console. "
            "Bright modern office with warm lighting, blurred background. "
            "Professional LinkedIn-style portrait but more relaxed. "
            "High quality, natural photography style, no text."
        ),
    },
    {
        "nombre": "resultados-rankings.jpg",
        "size": "1792x1024",
        "quality": "hd",
        "prompt": (
            "Professional SEO results dashboard mockup. "
            "Clean modern analytics interface showing: organic traffic graph with strong upward trend (+180%), "
            "keyword ranking table with positions jumping from 45 to position 1, "
            "Google Search Console traffic chart going up sharply, "
            "green upward arrows everywhere. Orange and white color scheme on dark background. "
            "No real brand names. Realistic UI style. No text labels except numbers and percentages. "
            "High quality wide landscape."
        ),
    },
    {
        "nombre": "sevilla-ciudad.jpg",
        "size": "1792x1024",
        "quality": "hd",
        "prompt": (
            "Beautiful aerial panoramic view of Seville Spain at golden hour. "
            "Giralda tower and Cathedral prominent, Triana neighborhood visible across the Guadalquivir river. "
            "Warm orange and golden tones. Cinematic professional photography style. "
            "No text. No overlays. Pure landscape photo quality."
        ),
    },
]


def descargar_imagen(url: str, destino: Path) -> None:
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    destino.write_bytes(r.content)


def generar_todas():
    print(f"Generando {len(IMAGENES)} imágenes con DALL-E 3...\n")
    for img in IMAGENES:
        ruta = OUTPUT_DIR / img["nombre"]
        print(f"  → {img['nombre']} ...", end=" ", flush=True)
        try:
            respuesta = client.images.generate(
                model="dall-e-3",
                prompt=img["prompt"],
                n=1,
                size=img["size"],
                quality=img["quality"],
                response_format="url",
            )
            url = respuesta.data[0].url
            descargar_imagen(url, ruta)
            print(f"✓ guardada en {ruta}")
        except Exception as e:
            print(f"✗ ERROR: {e}")

    print(f"\n✅ Listo. Imágenes en: {OUTPUT_DIR.resolve()}")
    print("\nReferencia de uso en index.html:")
    for img in IMAGENES:
        print(f"  assets/generated/{img['nombre']}")


if __name__ == "__main__":
    generar_todas()
