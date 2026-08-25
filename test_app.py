import os
import unittest
from unittest.mock import patch

from app import App


class AppEnvironmentTests(unittest.TestCase):
    @patch.dict(os.environ, {}, clear=True)
    def test_tracker_lists_accept_json_array(self):
        with patch.dict(
            os.environ,
            {
                "TRACKER_LISTS": '["https://example.com/one.txt", "https://example.com/two.txt"]',
                "TRACKER_PRIORITY": "1,0",
            },
        ):
            app = App()

        self.assertEqual(
            app.trackers_lists,
            ["https://example.com/one.txt", "https://example.com/two.txt"],
        )
        self.assertEqual(
            app.tracker_updater.urls,
            ["https://example.com/two.txt", "https://example.com/one.txt"],
        )

    @patch.dict(
        os.environ,
        {"TRACKER_LISTS": "https://example.com/one.txt|https://example.com/two.txt"},
        clear=True,
    )
    def test_tracker_lists_retain_pipe_delimited_compatibility(self):
        app = App()

        self.assertEqual(
            app.trackers_lists,
            ["https://example.com/one.txt", "https://example.com/two.txt"],
        )

    def test_tracker_lists_reject_non_string_json_values(self):
        with self.assertRaises(ValueError):
            App.parse_tracker_lists('["https://example.com/one.txt", 2]')

    @patch.dict(os.environ, {"TRACKERS_LIST": "https://example.com/legacy.txt"}, clear=True)
    def test_legacy_tracker_list_overrides_default(self):
        app = App()

        self.assertEqual(app.trackers_lists, ["https://example.com/legacy.txt"])
        self.assertEqual(app.tracker_updater.urls, ["https://example.com/legacy.txt"])


if __name__ == "__main__":
    unittest.main()
