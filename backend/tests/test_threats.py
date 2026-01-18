import unittest
from backend.app import app, db
from backend.models.threat_log import ThreatLog

class ThreatsTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
        self.client = app.test_client()
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()

    def test_get_threats(self):
        response = self.client.get('/api/threats')
        self.assertEqual(response.status_code, 200)

    def test_add_threat(self):
        response = self.client.post('/api/threats', json={
            'timestamp': '2025-01-12T10:00:00',
            'severity': 'High',
            'description': 'Test Threat'
        })
        self.assertEqual(response.status_code, 201)

if __name__ == '__main__':
    unittest.main()
