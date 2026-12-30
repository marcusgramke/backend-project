from flask import Blueprint


main_bp = Blueprint("main", __name__)

@main_bp.route("/knock")
def knock():
    return "whos there"
