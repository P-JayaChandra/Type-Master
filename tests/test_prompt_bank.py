import unittest
from data.race_prompt_bank import RACE_PROMPTS

class PromptBankTests(unittest.TestCase):
    def test_bank_contains_one_hundred_thousand_prompts(self):
        self.assertEqual(len(RACE_PROMPTS), 100000)

    def test_prompts_are_unique(self):
        self.assertEqual(len(RACE_PROMPTS), len(set(RACE_PROMPTS)))

    def test_prompts_are_nonempty_sentences(self):
        self.assertTrue(all(isinstance(p, str) and p.endswith(".") for p in RACE_PROMPTS))

if __name__ == "__main__":
    unittest.main()
