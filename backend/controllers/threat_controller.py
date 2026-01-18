from backend.models.threat_log import ThreatLog
from backend.app import db
from flask import jsonify

def get_all_threats():
    threats = ThreatLog.query.all()
    return jsonify([threat.to_dict() for threat in threats])

def create_threat(data):
    new_threat = ThreatLog(
        timestamp=data['timestamp'],
        severity=data['severity'],
        description=data['description']
    )
    db.session.add(new_threat)
    db.session.commit()
    return jsonify({'message': 'Threat added successfully'}), 201
