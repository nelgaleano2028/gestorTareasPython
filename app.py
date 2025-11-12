from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'tu-clave-secreta-aqui-cambiala-en-produccion'

# Lista temporal para almacenar tareas (en producción usarías una base de datos)
tareas = []

@app.route('/')
def index():
    """Página principal que muestra todas las tareas"""
    return render_template('index.html', tareas=tareas)

@app.route('/agregar', methods=['GET', 'POST'])
def agregar_tarea():
    """Agregar una nueva tarea"""
    if request.method == 'POST':
        titulo = request.form.get('titulo')
        descripcion = request.form.get('descripcion', '')
        
        if titulo:
            nueva_tarea = {
                'id': len(tareas) + 1,
                'titulo': titulo,
                'descripcion': descripcion,
                'completada': False,
                'fecha_creacion': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            tareas.append(nueva_tarea)
            flash('Tarea agregada exitosamente', 'success')
            return redirect(url_for('index'))
        else:
            flash('El título es requerido', 'error')
    
    return render_template('agregar.html')

@app.route('/completar/<int:tarea_id>')
def completar_tarea(tarea_id):
    """Marcar una tarea como completada"""
    for tarea in tareas:
        if tarea['id'] == tarea_id:
            tarea['completada'] = not tarea['completada']
            flash('Tarea actualizada', 'success')
            break
    return redirect(url_for('index'))

@app.route('/eliminar/<int:tarea_id>', methods=['POST'])
def eliminar_tarea(tarea_id):
    """Eliminar una tarea"""
    global tareas
    tareas = [t for t in tareas if t['id'] != tarea_id]
    flash('Tarea eliminada', 'success')
    return redirect(url_for('index'))

@app.route('/editar/<int:tarea_id>', methods=['GET', 'POST'])
def editar_tarea(tarea_id):
    """Editar una tarea"""
    tarea = next((t for t in tareas if t['id'] == tarea_id), None)
    if not tarea:
        flash('Tarea no encontrada', 'error')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        titulo = request.form.get('titulo')
        descripcion = request.form.get('descripcion', '')
        if titulo:
            tarea['titulo'] = titulo
            tarea['descripcion'] = descripcion
            tarea['fecha_actualizacion'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            flash('Tarea actualizada', 'success')
            return redirect(url_for('index'))
        else:   
            flash('El título es requerido', 'error')
    return render_template('editar.html', tarea=tarea)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)