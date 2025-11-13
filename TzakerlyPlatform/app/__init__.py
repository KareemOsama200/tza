from flask import Flask
from flask_login import LoginManager
from app.models import db, User
import os

login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    
    app.config['SECRET_KEY'] = os.environ.get('SESSION_SECRET', 'dev-secret-key-change-in-production')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tzakerly.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024
    app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'uploads')
    
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    with app.app_context():
        db.create_all()
        
        admin = User.query.filter_by(role='admin').first()
        if not admin:
            admin = User(
                full_name='Super Admin',
                email='admin@tzakerly.com',
                phone='01000000000',
                role='admin',
                faculty='Science',
                university='Alexandria'
            )
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print('Super Admin created: admin@tzakerly.com / admin123')
    
    from app.routes import main, auth, student, admin as admin_bp
    app.register_blueprint(main.bp)
    app.register_blueprint(auth.bp)
    app.register_blueprint(student.bp)
    app.register_blueprint(admin_bp.bp)
    
    return app
