from app import create_app
app = create_app()
with app.app_context():
    from app.models import db
    try:
        db.engine.connect()
        print('✅ CONEXIÓN EXITOSA a PostgreSQL!')
    except Exception as e:
        print('❌ Error de conexión:', e)
