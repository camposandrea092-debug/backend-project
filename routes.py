from flask import Blueprint, current_app

main = Blueprint('main', __name__)

def index():
    print("SECRET_KEY from config:", current_app.config["SECRET_KEY"])
    return 'Task Manager is running!'