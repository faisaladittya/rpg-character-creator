import unittest

from character_creator import create_character


class TestCreateCharacter(unittest.TestCase):
    def test_valid_character_output(self):
        self.assertEqual(
            create_character('ren', 4, 2, 1),
            'ren\n'
            'STR ●●●●○○○○○○\n'
            'INT ●●○○○○○○○○\n'
            'CHA ●○○○○○○○○○',
        )

    def test_each_stat_line_has_ten_dots(self):
        lines = create_character('ada', 3, 3, 1).splitlines()
        self.assertEqual(lines[0], 'ada')
        for line in lines[1:]:
            self.assertEqual(line.count('●') + line.count('○'), 10)

    def test_name_must_be_a_string(self):
        self.assertEqual(create_character(7, 4, 2, 1),
                         'The character name should be a string')

    def test_name_must_not_be_empty(self):
        self.assertEqual(create_character('', 4, 2, 1),
                         'The character should have a name')

    def test_name_must_not_be_too_long(self):
        self.assertEqual(create_character('abcdefghijk', 4, 2, 1),
                         'The character name is too long')

    def test_ten_character_name_is_allowed(self):
        self.assertTrue(create_character('abcdefghij', 4, 2, 1)
                        .startswith('abcdefghij\n'))

    def test_name_must_not_contain_spaces(self):
        self.assertEqual(create_character('ren ada', 4, 2, 1),
                         'The character name should not contain spaces')

    def test_stats_must_be_integers(self):
        self.assertEqual(create_character('ren', 4.0, 2, 1),
                         'All stats should be integers')

    def test_boolean_stats_are_rejected(self):
        self.assertEqual(create_character('ren', True, 3, 3),
                         'All stats should be integers')

    def test_stat_below_one_is_rejected(self):
        self.assertEqual(create_character('ren', 0, 4, 3),
                         'All stats should be no less than 1')

    def test_stat_above_four_is_rejected(self):
        self.assertEqual(create_character('ren', 5, 1, 1),
                         'All stats should be no more than 4')

    def test_stats_must_total_seven_points(self):
        self.assertEqual(create_character('ren', 2, 2, 2),
                         'The character should start with 7 points')


if __name__ == '__main__':
    unittest.main()
