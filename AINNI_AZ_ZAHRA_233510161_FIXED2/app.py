from flask import Flask
from config import Config
from models import db, login_manager
from models.user import User

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Silakan login terlebih dahulu.'
    login_manager.login_message_category = 'warning'

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp
    from routes.products import products_bp
    from routes.logs import logs_bp
    from routes.conditions import conditions_bp
    from routes.history import history_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(products_bp)
    app.register_blueprint(logs_bp)
    app.register_blueprint(conditions_bp)
    app.register_blueprint(history_bp)

    with app.app_context():
        import os
        # Buat folder database hanya jika bukan di Vercel
        if not os.environ.get('VERCEL'):
            os.makedirs('database', exist_ok=True)
        db.create_all()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
