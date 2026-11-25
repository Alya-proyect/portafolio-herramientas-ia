from pathlib import Path
from time import perf_counter

import gradio as gr
from transformers import pipeline

clasificador = pipeline("image-classification",
model="google/mobilenet_v2_1.0_224")

def clasificar(imagen):
    inicio = perf_counter()
    resultados = clasificador(imagen, top_k=3)
    segundos = perf_counter() - inicio
    etiquetas = {r["label"]: r["score"] for r in resultados}
    return etiquetas, f"{segundos:.2f} s"

carpeta_ejemplos = Path(__file__).parent / "ejemplos"
demo = gr.Interface(
    fn=clasificar,
    inputs=gr.Image(type="pil"),
    outputs=[
        gr.Label(num_top_classes=3),
        gr.Textbox(label="Tiempo de inferencia"),
    ],
    title="¿Qué hay en la foto?",
    description="Usa el modelo google/mobilenet_v2_1.0_224 para clasificar la imagen.",
    examples=[
        [str(carpeta_ejemplos / "carro.jpg")],
        [str(carpeta_ejemplos / "mi-foto.jpg")],
    ],
)
demo.launch()
