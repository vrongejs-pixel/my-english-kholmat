import unittest

from situation_curriculum import CURRICULUM, curriculum_coverage, get_dialogue, get_lesson, validate_curriculum


EXPECTED_SITUATIONS = {
    "О себе", "На работе", "Поиск работы", "Собеседование", "В магазине",
    "На улице", "На транспорте", "С другом", "В ресторане", "На прогулке",
    "Знакомство", "В аэропорту", "В гостинице", "С семьёй", "У врача",
    "По телефону", "На стройке", "Покупка одежды", "Учёба", "В банке",
    "Поиск квартиры",
}


class CurriculumTests(unittest.TestCase):
    def test_records_have_valid_structure(self):
        self.assertEqual(validate_curriculum(), [])

    def test_levels_are_explicit_and_separate(self):
        self.assertTrue(CURRICULUM)
        self.assertTrue(all(key[2] in {"A1", "A2"} for key in CURRICULUM))
        self.assertTrue(any(key[2] == "A1" for key in CURRICULUM))
        self.assertTrue(any(key[2] == "A2" for key in CURRICULUM))

    def test_initial_bank_covers_all_21_situations(self):
        actual = {key[0] for key in CURRICULUM}
        self.assertEqual(actual, EXPECTED_SITUATIONS)

    def test_no_duplicate_keys_and_nonempty_lessons(self):
        self.assertEqual(len(CURRICULUM), len(set(CURRICULUM)))
        self.assertTrue(all(items for items in CURRICULUM.values()))

    def test_every_subtopic_has_a1_and_a2(self):
        self.assertEqual(len(CURRICULUM), 95 * 2)
        for situation, subtopic, level in CURRICULUM:
            lesson = get_lesson(situation, subtopic, level)
            self.assertIsNotNone(lesson)
            self.assertEqual(len(lesson), 6)
            self.assertEqual(len(get_dialogue(situation, subtopic, level)), 2)

    def test_coverage_report_is_consistent(self):
        report = curriculum_coverage()
        self.assertEqual(report["total_keys"], len(CURRICULUM))
        self.assertEqual(report["lesson_count"], sum(map(len, CURRICULUM.values())))
        self.assertEqual(report["issues"], [])


if __name__ == "__main__":
    unittest.main()
