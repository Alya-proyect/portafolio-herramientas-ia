# Actividad 2 · Parcial III — Clasificador con traducción (Opción B)

Aplicación web desarrollada con **Gradio** que clasifica imágenes mediante **MobileNetV2** y traduce la etiqueta principal de inglés a español utilizando un modelo de traducción neuronal de Helsinki-NLP.

## Cómo ejecutar la aplicación

1. Entra a la carpeta de la actividad, crea el entorno virtual y actívalo (en Git Bash):
   ```bash
   cd extra-parcial-3
   python -m venv .venv
   source .venv/Scripts/activate
   ```
2. Instala las dependencias necesarias:
   ```bash
   pip install -r requirements.txt
   ```
3. Ejecuta la aplicación y abre `http://127.0.0.1:7860` en el navegador:
   ```bash
   python app.py
   ```

## Modelos utilizados

| Identificador | Tarea | Licencia |
| :--- | :--- | :--- |
| `google/mobilenet_v2_1.0_224` | Clasificación de imágenes (`image-classification`) | Apache-2.0 |
| `Helsinki-NLP/opus-mt-en-es` | Traducción automática inglés → español (`translation`) | CC-BY-4.0 |

## Análisis de tres traducciones literales o incorrectas

1. **`beach wagon, station wagon, wagon, estate car, beach waggon, station waggon, waggon` → `vagón de playa, vagón de estación, vagón, coche de propiedad, waggon playa, waggon estación, waggon`**
   * **Por qué ocurrió:** Ocurren tres fallos combinados. Primero, al traducir sin contexto visual, el modelo interpreta *wagon* y *station wagon* como vagones de ferrocarril (*vagón de estación*) en lugar de un automóvil familiar. Segundo, traduce *estate car* (término británico para auto familiar) palabra por palabra como «coche de propiedad» (*estate* = propiedad, *car* = coche). Tercero, las variantes ortográficas británicas con doble *g* (`waggon`) no están en su vocabulario estándar, por lo que las deja sin traducir.

2. **`running shoe` → `zapato de correr`**
   * **Por qué ocurrió:** El traductor realiza una traducción literal término por término (*running* = de correr, *shoe* = zapato). Aunque el significado se entiende, en español natural se utiliza *tenis* o *zapatillas deportivas*; al procesar etiquetas cortas aisladas, el modelo prioriza la equivalencia directa sobre el uso cotidiano del idioma.

3. **`chow, chow chow` → `chow, chow chow`**
   * **Por qué ocurrió:** Las etiquetas de ImageNet agrupan sinónimos separados por comas, lo que provoca una salida redundante. Además, al tratarse del nombre propio de una raza canina, el modelo lo conserva intacto sin agregar contexto (como *perro chow chow*), por lo que la traducción por sí sola no indica que se trata de un animal.
