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


    def test_a1_and_a2_model_answers_are_not_identical(self):
        pairs = {}
        for (situation, subtopic, level), lessons in CURRICULUM.items():
            pairs.setdefault((situation, subtopic), {})[level] = lessons[0][1].strip().lower()
        for topic, levels in pairs.items():
            with self.subTest(topic=topic):
                self.assertNotEqual(levels["A1"], levels["A2"])

    def test_a2_dialogue_question_is_not_just_the_model_answer(self):
        for key, lessons in CURRICULUM.items():
            if key[2] != "A2":
                continue
            for index, lesson in enumerate(lessons):
                answer = " ".join(lesson[1].lower().split())
                question = " ".join(lesson[3].lower().split())
                with self.subTest(key=key, index=index):
                    self.assertNotEqual(
                        answer.rstrip("?!.,"),
                        question.rstrip("?!.,"),
                    )


if __name__ == "__main__":
    unittest.main()
