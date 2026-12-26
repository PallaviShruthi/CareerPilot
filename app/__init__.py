from flask import Flask
from config import Config
from app.extensions import db, csrf, login_manager

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    csrf.init_app(app)
    login_manager.init_app(app)
    

    from app.routes import main
    from app.auth import auth
    app.register_blueprint(main)
    app.register_blueprint(auth)
    from app.profile import profile
    app.register_blueprint(profile)
    from app.skills import skills
    app.register_blueprint(skills)
    from app.api import api
    app.register_blueprint(api)
    from app.resume import resume
    app.register_blueprint(resume)
    from app import models
    from app.mentor import mentor
    app.register_blueprint(mentor)
    from app.interview import interview
    app.register_blueprint(interview)
    from app.applications import applications
    app.register_blueprint(applications)
    
    
    with app.app_context():
        db.create_all()

    return app