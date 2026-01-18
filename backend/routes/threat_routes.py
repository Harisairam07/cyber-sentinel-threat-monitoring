from flask import Blueprint, jsonify, request
from backend.controllers.threat_controller import get_all_threats, create_threat

threat_routes = Blueprint('threat_routes', __name__)

@threat_routes.route('/api/threats', methods=['GET'])
def fetch_threats():
    return get_all_threats()

@threat_routes.route('/api/threats', methods=['POST'])
def add_new_threat():
    data = request.json
    return create_threat(data)
