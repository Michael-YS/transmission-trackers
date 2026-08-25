import unittest

from torrents_updater import build_tracker_tiers


class BuildTrackerTiersTests(unittest.TestCase):
    def test_deduplicates_across_tiers_and_preserves_priority(self):
        tiers = build_tracker_tiers(
            [["udp://best", "udp://shared"], ["udp://shared", "udp://other"]],
            ["udp://existing", "udp://shared"],
        )

        self.assertEqual(
            tiers,
            [
                ["udp://best", "udp://shared"],
                ["udp://other", "udp://existing"],
            ],
        )

    def test_deduplicates_existing_trackers(self):
        tiers = build_tracker_tiers([], ["udp://existing", "udp://existing"])

        self.assertEqual(tiers, [["udp://existing"]])


if __name__ == "__main__":
    unittest.main()
