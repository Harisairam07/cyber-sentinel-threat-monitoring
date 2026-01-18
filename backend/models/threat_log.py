from backend.app import db

class ThreatLog(db.Model):
    __tablename__ = 'threat_logs'
    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.String(50))
    severity = db.Column(db.String(20))
    description = db.Column(db.String(200))

    def to_dict(self):
        return {
            'id': self.id,
            'timestamp': self.timestamp,
            'severity': self.severity,
            'description': self.description,
        }
