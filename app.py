from flask import Flask
from flask_login import LoginManager
from config import *
from models import db, User
from routes import auth, admin, teacher, student

app = Flask(__name__)
app.config.from_object('config')
db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'

@login_manager.user_loader
def load_user(uid):
    return User.query.get(int(uid))

app.register_blueprint(auth.bp)
app.register_blueprint(admin.bp)
app.register_blueprint(teacher.bp)
app.register_blueprint(student.bp)

if __name__ == '__main__':
    # 初始化数据库和管理员账号
    with app.app_context():
        db.create_all()
        ad = User.query.filter_by(username='admin').first()
        if not ad:
            ad = User(username='admin', role='admin')
            ad.set_pwd('123456')
            db.session.add(ad)
            db.session.commit()
    app.run(debug=True)