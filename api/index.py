from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

# Base de datos simulada en memoria (para Vercel)
# Nota: En producción deberías usar una base de datos real
citas_db = []

@app.route('/health')
@app.route('/api/health')
def health_check():
    return jsonify({
        "status": "ok",
        "message": "API de Citas Médicas funcionando correctamente en Vercel",
        "timestamp": datetime.now().isoformat()
    })

@app.route('/agendar-cita', methods=['POST'])
@app.route('/api/agendar-cita', methods=['POST'])
def agendar_cita():
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"success": False, "error": "No se recibieron datos"}), 400
        
        if not data.get('nombre_paciente'):
            return jsonify({"success": False, "error": "El nombre del paciente es requerido"}), 400
        
        if not data.get('telefono'):
            return jsonify({"success": False, "error": "El teléfono es requerido"}), 400
        
        if not data.get('fecha_hora'):
            return jsonify({"success": False, "error": "La fecha y hora son requeridas"}), 400
        
        nueva_cita = {
            "id": len(citas_db) + 1,
            "nombre_paciente": data.get('nombre_paciente'),
            "telefono": data.get('telefono'),
            "fecha_hora": data.get('fecha_hora'),
            "motivo_consulta": data.get('motivo_consulta', ''),
            "doctor_preferido": data.get('doctor_preferido', ''),
            "es_primera_vez": data.get('es_primera_vez', False),
            "fecha_registro": datetime.now().isoformat(),
            "estado": "agendada"
        }
        
        citas_db.append(nueva_cita)
        
        return jsonify({
            "success": True,
            "message": "Cita agendada exitosamente",
            "cita": nueva_cita
        }), 201
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/citas')
@app.route('/api/citas')
def obtener_citas():
    try:
        return jsonify({"success": True, "total": len(citas_db), "citas": citas_db})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/citas/<int:cita_id>')
@app.route('/api/citas/<int:cita_id>')
def obtener_cita(cita_id):
    try:
        cita = next((c for c in citas_db if c['id'] == cita_id), None)
        
        if cita:
            return jsonify({"success": True, "cita": cita})
        else:
            return jsonify({"success": False, "error": "Cita no encontrada"}), 404
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/citas/buscar')
@app.route('/api/citas/buscar')
def buscar_citas():
    try:
        nombre = request.args.get('nombre', '').lower()
        telefono = request.args.get('telefono', '')
        
        resultado = citas_db
        
        if nombre:
            resultado = [c for c in resultado if nombre in c['nombre_paciente'].lower()]
        
        if telefono:
            resultado = [c for c in resultado if telefono in c['telefono']]
        
        return jsonify({"success": True, "total": len(resultado), "citas": resultado})
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# Este es el manejador para Vercel
app = app
