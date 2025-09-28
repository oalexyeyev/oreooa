from flask import Blueprint , render_template
from flask_login import login_required, current_user
from passlib.hash import sha256_crypt
from flask import *
from .models import Photo, Hunter
from . import db
import hashlib
main = Blueprint('main', __name__)
@main.before_app_request
def debug():
    ip = request.headers.get("X-Forwarded-For", request.remote_addr).split(",")[0]
    print (ip)
    ip_hashed =hashlib.sha256(str.encode(ip)).hexdigest()
    hunter_entry = Hunter.query.filter_by(ip_hash=ip_hashed).first()
    # hunter_entry = Hunter.query.all()
    print (ip)
    print (ip_hashed)

    headers_dict = dict(request.headers)
    print("=== All request headers ===")
    for key, value in headers_dict.items():
        print(f"{key}: {value}")

    # for hunte in hunter_entry:
    #    print("Hunter IP hash:", hunte.ip_hash)
    # if ip == "172.20.10.2":
    # if ip == "192.168.56.1":
    #     return redirect("https://zakon.rada.gov.ua/laws/show/2341-14/paran1668#n1668")

    if hunter_entry:
        return redirect("https://zakon.rada.gov.ua/laws/show/2341-14/paran1668#n1668")
@main.route('/')
def index():
    photos = Photo.query.all()
    print()
    return render_template('index.html', photos=photos)

@main.route('/profile')
@login_required
def profile():
    return render_template('profile.html', name=current_user.username)

if __name__ == '__main__':
    app = Flask(__name__)
    app.register_blueprint(main)
    app.run(debug=True)
