# 📋 Gestor de Tareas

Una aplicación web simple para gestionar tareas desarrollada con Flask. Permite crear, editar, completar y eliminar tareas de manera intuitiva.

## ✨ Características

- ✅ **Agregar tareas**: Crea nuevas tareas con título y descripción opcional
- ✅ **Editar tareas**: Modifica el título y descripción de tareas existentes
- ✅ **Completar/Desmarcar tareas**: Marca tareas como completadas o vuelve a marcarlas como pendientes
- ✅ **Eliminar tareas**: Elimina tareas que ya no necesitas
- ✅ **Interfaz moderna**: Diseño responsive con Bootstrap 5
- ✅ **Mensajes flash**: Notificaciones de éxito y error para las acciones realizadas
- ✅ **Fechas de creación y actualización**: Cada tarea incluye la fecha y hora de creación, y se registra cuando se actualiza

## 🛠️ Tecnologías Utilizadas

- **Python 3.x**
- **Flask 3.0+**: Framework web de Python
- **Bootstrap 5**: Framework CSS para el diseño responsive
- **Jinja2**: Motor de plantillas (incluido con Flask)

## 📋 Requisitos Previos

- Python 3.7 o superior
- pip (gestor de paquetes de Python)

## 🚀 Instalación

1. **Clona o descarga este repositorio**

2. **Navega al directorio del proyecto**
   ```bash
   cd gestorTareas
   ```

3. **Instala las dependencias**
   ```bash
   python -m pip install -r requirements.txt
   ```

## ▶️ Uso

1. **Ejecuta la aplicación**
   ```bash
   python app.py
   ```

2. **Abre tu navegador** y visita:
   ```
   http://localhost:5000
   ```
   o
   ```
   http://127.0.0.1:5000
   ```

3. **Comienza a gestionar tus tareas**:
   - Haz clic en "Nueva Tarea" para agregar una tarea
   - Usa el botón "Editar" para modificar una tarea existente
   - Usa el botón "Completar" para marcar tareas como completadas
   - Usa el botón "Eliminar" para eliminar tareas

## 📁 Estructura del Proyecto

```
gestorTareas/
├── app.py                 # Aplicación principal Flask
├── requirements.txt       # Dependencias del proyecto
├── README.md             # Este archivo
├── .gitignore            # Archivos ignorados por Git
├── templates/            # Plantillas HTML
│   ├── base.html         # Plantilla base
│   ├── index.html        # Página principal (lista de tareas)
│   ├── agregar.html      # Formulario para agregar tareas
│   └── editar.html       # Formulario para editar tareas
└── static/               # Archivos estáticos
    └── style.css         # Estilos CSS personalizados
```

## 🔧 Configuración

### Cambiar la clave secreta

Por seguridad, cambia la clave secreta en `app.py` antes de usar en producción:

```python
app.secret_key = 'tu-clave-secreta-aqui-cambiala-en-produccion'
```

Puedes generar una clave secreta segura con:

```python
import secrets
print(secrets.token_hex(16))
```

## ⚠️ Notas Importantes

- **Almacenamiento temporal**: Las tareas se almacenan en memoria (lista Python). Esto significa que **se perderán al reiniciar el servidor**. Para producción, se recomienda usar una base de datos (SQLite, PostgreSQL, MySQL, etc.).

- **Modo debug**: La aplicación está configurada con `debug=True` para desarrollo. **No uses esto en producción**.

- **Host y puerto**: La aplicación está configurada para escuchar en todas las interfaces (`0.0.0.0`) en el puerto 5000. Puedes modificarlo en `app.py` si es necesario.

## 🔮 Mejoras Futuras

- [ ] Integración con base de datos (SQLite/PostgreSQL)
- [ ] Autenticación de usuarios
- [ ] Categorías/etiquetas para tareas
- [ ] Fechas de vencimiento
- [ ] Búsqueda y filtrado de tareas
- [ ] Exportar/importar tareas
- [ ] API REST para integración con otras aplicaciones

## 📝 Licencia

Este proyecto es de código abierto y está disponible para uso personal y educativo.

## 👤 Autor

Desarrollado como proyecto de aprendizaje de Flask.

---

**¡Disfruta gestionando tus tareas!** 🎉

