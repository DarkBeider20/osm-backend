import os
import random
import pandas as pd
import matplotlib
import osmnx as ox
from flask import Flask, jsonify, request, send_from_directory

# Usar el backend 'Agg' para matplotlib, necesario en servidores web 
# para que no intente abrir ventanas visuales.
matplotlib.use('Agg')

app = Flask(__name__)

# Asegurarse de que el directorio static exista
STATIC_DIR = os.path.join(app.root_path, 'static')
os.makedirs(STATIC_DIR, exist_ok=True)


def generar_dataset_y_grafo_core(lugar):

    print(f"📥 Descargando la red vial de {lugar} desde OpenStreetMap...")
    # network_type='drive' indica que es para automóviles
    G = ox.graph_from_place(lugar, network_type='drive')
    
    nodes_count = len(G.nodes)
    edges_count = len(G.edges)
    print(f"✅ Grafo descargado: {nodes_count} intersecciones (nodos) y {edges_count} calles (aristas).")

    print("🗺️ Generando visualización topológica...")
    nombre_imagen = "grafo_visualizacion_UPC.png"
    ruta_imagen = os.path.join(STATIC_DIR, nombre_imagen)
    

    fig, ax = ox.plot_graph(
        G,
        bgcolor='#111111',
        node_color='cyan',
        node_size=5,
        edge_color='#555555',
        edge_linewidth=0.5,
        show=False,
        save=True,
        filepath=ruta_imagen
    )
    print(f"📸 Imagen guardada en {ruta_imagen}")

    print("📊 Procesando datos para el CSV...")
    registros = []

    for u, v, key, data in G.edges(keys=True, data=True):
        distancia = data.get('length', 1.0)
        vel_max = data.get('maxspeed', 50)
        if isinstance(vel_max, list):
            vel_max = vel_max[0]
        vel_max_int = int(vel_max) if str(vel_max).isdigit() else 50

        registros.append({
            'origen': u,
            'destino': v,
            'distancia_m': round(float(distancia), 2),
            'vel_max_kmh': vel_max_int,
            'factor_trafico': round(random.uniform(0.2, 1.0), 2),
            'tiene_semaforo': random.choice([True, False, False])
        })

    df = pd.DataFrame(registros)
    nombre_csv = "dataset_vial_lima.csv"
    ruta_csv = os.path.join(STATIC_DIR, nombre_csv)
    df.to_csv(ruta_csv, index=False)
    
    print(f"📁 Dataset exportado. Total de registros: {len(df)}")
    
    return {
        "nodos": nodes_count,
        "aristas": edges_count,
        "total_registros_csv": len(df),
        "url_imagen": f"/static/{nombre_imagen}",
        "url_csv": f"/static/{nombre_csv}"
    }


@app.route('/')
def home():
    return jsonify({
        "message": "API de Análisis de Redes Viales (OSMnx + Flask)",
        "endpoints": {
            "Generar grafo": "POST /api/generar_grafo (body: {'lugar': 'Lince, Lima, Peru'})",
            "Descargar archivos": "GET /static/<filename>"
        }
    })


@app.route('/api/generar_grafo', methods=['POST'])
def generar_grafo_endpoint():
    data = request.get_json() or {}
    lugar = data.get('lugar', 'Lince, Lima, Peru')
    
    try:
        resultado = generar_dataset_y_grafo_core(lugar)
        return jsonify({
            "status": "success",
            "message": f"Grafo procesado exitosamente para: {lugar}",
            "data": resultado
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500



@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory(STATIC_DIR, filename)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
