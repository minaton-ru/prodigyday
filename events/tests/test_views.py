from django.test import SimpleTestCase

from events.views import how_many_years


class YearLabelTest(SimpleTestCase):
    def test_current_year(self):
        self.assertEqual(how_many_years(0), 'текущий год')

    def test_previous_years(self):
        for years, label in ((1, '1 год назад'), (3, '3 года назад'),
                             (10, '10 лет назад')):
            with self.subTest(years=years):
                self.assertEqual(how_many_years(years), label)
