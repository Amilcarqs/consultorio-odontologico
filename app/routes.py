from flask import Blueprint, render_template, request, redirect, url_for, jsonify
from app.models import db, Paciente, Doctor, Cita
from datetime import datetime

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    return render_template('index.html')

@main_bp.route('/pacientes')
def listar_pacientes():
    pacientes = Paciente.query.all()
    return render_template('pacientes/lista.html', pacientes=pacientes)

@main_bp.route('/pacientes/nuevo', methods=['GET', 'POST'])
def nuevo_paciente():
    if request.method == 'POST':
        try:
            paciente = Paciente(
                nombre=request.form['nombre'],
                apellido=request.form['apellido'],
                email=request.form['email'],
                telefono=request.form['telefono'],
                fecha_nacimiento=datetime.strptime(request.form['fecha_nacimiento'], '%Y-%m-%d'),
                alergias=request.form.get('alergias', '')
            )
            db.session.add(paciente)
            db.session.commit()
            return redirect(url_for('main.listar_pacientes'))
        except Exception as e:
            return f"Error: {str(e)}"
    
    return render_template('pacientes/nuevo.html')

@main_bp.route('/api/pacientes')
def api_pacientes():
    pacientes = Paciente.query.all()
    resultado = []
    for paciente in pacientes:
        resultado.append({
            'id': paciente.id,
            'nombre': paciente.nombre,
            'apellido': paciente.apellido,
            'email': paciente.email,
            'telefono': paciente.telefono
        })
    return jsonify(resultado)