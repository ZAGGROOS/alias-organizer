"""Unit tests for Alias Organizer — run with: python3 -m unittest -v"""
import os
import tempfile
import unittest

from alias_organizer import (
    add_alias,
    load_store,
    remove_alias,
    save_store,
    search_aliases,
    to_markdown,
)


class TestOrganizer(unittest.TestCase):
    def test_add_and_search(self):
        entries = []
        add_alias(entries, "Quiet-River-42@duck.com", used_for="Some Shop", note="signup")
        self.assertEqual(entries[0]["address"], "quiet-river-42@duck.com")
        self.assertEqual(len(search_aliases(entries, "shop")), 1)
        self.assertEqual(len(search_aliases(entries, "bank")), 0)

    def test_add_same_address_updates_instead_of_duplicating(self):
        entries = []
        add_alias(entries, "a@duck.com", used_for="Old")
        add_alias(entries, "a@duck.com", used_for="New")
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["used_for"], "New")

    def test_invalid_address_rejected(self):
        with self.assertRaises(ValueError):
            add_alias([], "not-an-email")

    def test_remove(self):
        entries = []
        add_alias(entries, "a@duck.com")
        self.assertTrue(remove_alias(entries, "a@duck.com"))
        self.assertFalse(remove_alias(entries, "a@duck.com"))

    def test_store_roundtrip_and_markdown(self):
        entries = []
        add_alias(entries, "a@duck.com", used_for="Shop")
        fd, path = tempfile.mkstemp(suffix=".json")
        os.close(fd)
        try:
            save_store(path, entries)
            self.assertEqual(load_store(path), entries)
        finally:
            os.unlink(path)
        self.assertIn("a@duck.com", to_markdown(entries))


if __name__ == "__main__":
    unittest.main()
