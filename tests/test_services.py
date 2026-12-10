import unittest
from services.progression import level_from_xp, award_race_xp
from services.validation import validate_race_payload
from services.race_engine import RaceEngine
from services.replay import validate_replay, replay_summary
from services.daily_challenges import challenge_for_day
from datetime import date

class ServiceTests(unittest.TestCase):
    def test_progression(self):
        self.assertEqual(level_from_xp(100).level, 2)
        self.assertGreater(award_race_xp(50, 98, 1, 60), 0)
    def test_validation(self):
        row=validate_race_payload({"name":"Chandu","wpm":45,"accuracy":98,"place":1,"duration":60})
        self.assertEqual(row["wpm"],45)
        with self.assertRaises(ValueError): validate_race_payload({"wpm":999})
    def test_race_engine(self):
        engine=RaceEngine("demo",["player","ai"],track_length=1.0)
        snap=engine.update({"player":1.0})
        self.assertEqual(snap.leader,"player")
    def test_replay(self):
        events=validate_replay([{"at_ms":0,"event":"race_start"},{"at_ms":100,"event":"progress","progress":.5,"wpm":40}])
        self.assertEqual(replay_summary(events)["peak_wpm"],40)
    def test_daily_challenge_is_stable(self):
        day=date(2026,12,10)
        self.assertEqual(challenge_for_day(day),challenge_for_day(day))

if __name__ == "__main__": unittest.main()
