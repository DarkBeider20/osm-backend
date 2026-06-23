#  Backend OSMnx + Flask
**Autor:** David Vivar

Este es un proyecto de backend desarrollado en Python utilizando **Flask**. Su propósito principal es conectarse a OpenStreetMap usando la librería **OSMnx** para descargar redes viales, generar un dataset (CSV) con las características de las calles (como velocidad máxima, factor de tráfico) y generar una imagen topológica del grafo.

##  Estructura del proyecto
- `main.py`: Archivo principal que levanta el servidor de Flask y expone los endpoints de la API.
- `test_api.py`: Script de prueba (cliente) para hacer peticiones GET y POST al servidor sin necesidad de usar Postman.
- `requirements.txt`: Lista de dependencias de Python necesarias para el proyecto.
- `static/`: Carpeta (se genera automáticamente) donde se guardan las imágenes `.png` y los datasets `.csv`.

---

##  Pasos para ejecutar el proyecto

### 1. Preparar el entorno e instalar dependencias
Abre una terminal en PyCharm (asegúrate de estar en la carpeta raíz del proyecto `C:\Users\steve\PyCharmMiscProject`).

Si estás usando un entorno virtual (como `.venv`), asegúrate de tenerlo activado. Luego instala las librerías necesarias ejecutando:

```bash
pip install -r requirements.txt
```
*(Opcional: Si el `test_api.py` marca error porque falta la librería `requests`, instálala usando `pip install requests`)*.

### 2. Iniciar el servidor web (Backend)
En la misma terminal, inicia tu aplicación de Flask con el siguiente comando:

```bash
python main.py
```
Verás un mensaje indicando que el servidor está corriendo en `http://127.0.0.1:5000/` o `http://localhost:5000/`. 
**⚠️ Importante:** Deja esta terminal abierta y corriendo.

---

##  Cómo probar la API (Usando `test_api.py`)

Para probar que la API puede generar el mapa y procesar los datos, usaremos el script `test_api.py`.

1. Abre una **nueva pestaña de terminal** en PyCharm (mientras la otra mantiene el servidor encendido).
2. Ejecuta el archivo de pruebas:

```bash
python test_api.py
```

### ¿Qué hace `test_api.py`?
1. **Petición GET:** Llama a la ruta raíz (`/`) para verificar que el servidor responda.
2. **Petición POST:** Envía un JSON al endpoint `/api/generar_grafo` con el dato `{"lugar": "Lince, Lima, Peru"}`. El servidor tomará esta información, descargará el mapa de OpenStreetMap, y creará la imagen y el CSV. *Esto puede tardar unos segundos*.

Al finalizar, la terminal te mostrará un mensaje de éxito (`"status": "success"`) junto con las URLs donde se guardaron los archivos.

---

## Visualizar los resultados (El Grafo)

Una vez que el `test_api.py` haya terminado exitosamente, puedes ver el mapa generado de cualquiera de las siguientes formas:

- **En el Navegador:** Ve a [http://localhost:5000/static/grafo_visualizacion_UPC.png](http://localhost:5000/static/grafo_visualizacion_UPC.png) para ver la imagen directamente.
- **En PyCharm:** Ve al panel de archivos a la izquierda, abre la carpeta `static/` y haz doble clic sobre `grafo_visualizacion_UPC.png` y el archivo `dataset_vial_lima.csv` para explorarlos.