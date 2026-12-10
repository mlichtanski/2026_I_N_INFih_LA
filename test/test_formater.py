import json
import unittest
import xml.etree.ElementTree as ET
from hello_world import formater


class TestFormater(unittest.TestCase):
    def test_plain_text(self):
        r = formater.plain_text("Hello", "Mateusz")
        self.assertEqual(r, "Mateusz Hello")

    def test_plain_uppercase(self):
        r = formater.plain_text_upper_case("Hello", "Mateusz")
        self.assertEqual(r, "MATEUSZ HELLO")

    def test_plain_lowercase(self):
        r = formater.plain_text_lower_case("Hello", "Mateusz")
        self.assertEqual(r, "mateusz hello")

    def test_format_to_json(self):
        r = formater.format_to_json("Hello", "Mateusz")
        data = json.loads(r)
        self.assertEqual(data, {"imie": "Mateusz", "msg": "Hello"})

    def test_format_to_xml(self):
        r = formater.format_to_xml("Hello", "Mateusz")
        root = ET.fromstring(r)
        self.assertEqual(root.tag, "greetings")
        self.assertEqual(root.find("name").text, "Mateusz")
        self.assertEqual(root.find("msg").text, "Hello")

    def test_get_formatted(self):
        self.assertEqual(
            formater.get_formatted("Hello", "Mateusz", formater.PLAIN),
            "Mateusz Hello",
        )
        self.assertEqual(
            formater.get_formatted("Hello", "Mateusz", formater.PLAIN_UP),
            "MATEUSZ HELLO",
        )
        self.assertEqual(
            formater.get_formatted("Hello", "Mateusz", formater.PLAIN_LO),
            "mateusz hello",
        )
        self.assertEqual(
            formater.get_formatted("Hello", "Mateusz", formater.JSON),
            '{"imie": "Mateusz", "msg": "Hello"}',
        )
        self.assertEqual(
            formater.get_formatted("Hello", "Mateusz", formater.XML),
            "<greetings><name>Mateusz</name><msg>Hello</msg></greetings>",
        )
        self.assertEqual(
            formater.get_formatted("Hello", "Mateusz", "unknown"),
            "",
        )
