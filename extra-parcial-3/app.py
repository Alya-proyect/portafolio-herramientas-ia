from pathlib import Path
from time import perf_counter
import gradio as gr
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM

clasificador = pipeline("image-classification", model="google/mobilenet_v2_1.0_224")

modelo_traductor = "Helsinki-NLP/opus-mt-en-es"
tokenizer = AutoTokenizer.from_pretrained(modelo_traductor)
traductor = AutoModelForSeq2SeqLM.from_pretrained(modelo_traductor)

def clasificar(imagen):
    inicio = perf_counter()
    resultados = clasificador(imagen, top_k=3)
    
    # Toma la etiqueta más probable en inglés y la traduce a español
    etiqueta_en = resultados[0]["label"]
    entradas = tokenizer(etiqueta_en, return_tensors="pt")
    salida_tokens = traductor.generate(**entradas)
    etiqueta_es = tokenizer.decode(salida_tokens[0], skip_special_tokens=True)
    
    segundos = perf_counter() - inicio
    etiquetas = {r["label"]: r["score"] for r in resultados}
    return etiquetas, etiqueta_es, f"{segundos:.2f} s"

carpeta_ejemplos = Path(__file__).parent / "ejemplos"
demo = gr.Interface(
    fn=clasificar,
    inputs=gr.Image(type="pil"),
    outputs=[
        gr.Label(num_top_classes=3, label="Clasificación (Inglés)"),
        gr.Textbox(label="Etiqueta principal (Español)"),
        gr.Textbox(label="Tiempo de inferencia"),
    ],
    title="¿Qué hay en la foto?",
    description="Clasifica con MobileNetV2 y traduce la etiqueta principal con Helsinki-NLP/opus-mt-en-es.",
    examples=[
        [str(carpeta_ejemplos / "carro.jpg")],
        [str(carpeta_ejemplos / "mi-foto.jpg")],
    ],
)

demo.launch()