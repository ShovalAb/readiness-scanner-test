import unittest
from app import route


class APITests(unittest.TestCase):
    def test_health_is_explicitly_demo(self):
        status, payload = route('/health')
        self.assertEqual(200, status)
        self.assertEqual('synthetic-demo', payload['environment'])

    def test_ticket_collection_is_synthetic(self):
        status, payload = route('/tickets')
        self.assertEqual(200, status)
        self.assertTrue(payload['synthetic'])
        self.assertEqual(2, len(payload['tickets']))
        self.assertEqual(2, len({ticket['id'] for ticket in payload['tickets']}))

    def test_unknown_route_is_not_found(self):
        self.assertEqual((404, {'error': 'not_found'}), route('/missing'))

    def test_query_parameters_are_not_reflected(self):
        self.assertEqual(route('/health'), route('/health?private=do-not-reflect'))


if __name__ == '__main__':
    unittest.main()
