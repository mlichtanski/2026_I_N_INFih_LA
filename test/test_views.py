import unittest
from hello_world import app
from hello_world.formater import SUPPORTED


class FlaskrTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        self.app = app.test_client()

    def test_outputs(self):
        rv = self.app.get('/outputs')
        s = str(rv.data)
        ','.join(SUPPORTED) in s

    def test_msg_with_output(self):
        rv = self.app.get('/?output=json')
        self.assertEqual(b'{ "imie":"Mateusz", "msg":"Hello World!"}', rv.data)

    def test_msg_with_xml(self):
        rv = self.app.get('/?output=xml')
        expected = (
            b'<greetings>\n'
            b'\t<name>Mateusz</name>\n'
            b'\t<msg>Hello World!</msg>\n'
            b'</greetings>\n'
        )
        self.assertEqual(expected, rv.data)

    def test_msg_with_name_and_output(self):
        rv = self.app.get('/?name=apolonia&output=json')
        expected = b'{ "imie":"apolonia", "msg":"Hello World!"}'
        self.assertEqual(expected, rv.data)
