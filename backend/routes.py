from . import app
import os
import json
from flask import jsonify, request, make_response, abort, url_for  # noqa; F401

SITE_ROOT = os.path.realpath(os.path.dirname(__file__))
json_url = os.path.join(SITE_ROOT, "data", "pictures.json")
data: list = json.load(open(json_url))

######################################################################
# RETURN HEALTH OF THE APP
######################################################################


@app.route("/health")
def health():
    return jsonify(dict(status="OK")), 200

######################################################################
# COUNT THE NUMBER OF PICTURES
######################################################################


@app.route("/count")
def count():
    """return length of data"""
    if data:
        return jsonify(length=len(data)), 200

    return {"message": "Internal server error"}, 500


######################################################################
# GET ALL PICTURES
######################################################################
@app.route("/picture", methods=["GET"])
def get_pictures():
    return jsonify(data), 200

######################################################################
# GET A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["GET"])
def get_picture_by_id(id):
    item = next((p for p in data if p["id"] == id), None)
    return (jsonify(item), 200) if item is not None else (jsonify(message="Picture not found"), 404)


######################################################################
# CREATE A PICTURE
######################################################################
@app.route("/picture", methods=["POST"])
def create_picture():
    item = request.get_json(silent=True)
    if not isinstance(item, dict) or not isinstance(item.get("id"), int):
        return jsonify(message="Invalid picture"), 400
    if any(p["id"] == item["id"] for p in data):
        return jsonify(Message="picture with id {} already present".format(item["id"])), 302
    data.append(item)
    return jsonify(item), 201

######################################################################
# UPDATE A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["PUT"])
def update_picture(id):
    item = next((p for p in data if p["id"] == id), None)
    if item is None:
        return jsonify(message="Picture not found"), 404
    changes = request.get_json(silent=True)
    if not isinstance(changes, dict):
        return jsonify(message="Invalid picture"), 400
    item.update(changes)
    item["id"] = id
    return jsonify(item), 200

######################################################################
# DELETE A PICTURE
######################################################################
@app.route("/picture/<int:id>", methods=["DELETE"])
def delete_picture(id):
    item = next((p for p in data if p["id"] == id), None)
    if item is None:
        return jsonify(message="Picture not found"), 404
    data.remove(item)
    return "", 204
