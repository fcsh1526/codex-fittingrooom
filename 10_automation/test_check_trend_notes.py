import datetime
import unittest
from check_trend_notes import check

A = 'source_1_url=https://www.one.test/a; source_1_date=2026-11-01; source_1_claim=coat; '
B = 'source_2_url=https://two.test/b; source_2_date=2026-12-01; source_2_claim=collar; '
NOTES = A+B+'taiwan_localization=light; screen_test=zip; visual_proof=high neck;'
DAY = datetime.date(2026,12,15)


class TrendNotes(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(check(NOTES,DAY),[])

    def test_vague_old_entry(self):
        self.assertIn('source_1_url',check('global_trend_source=國際秋冬系列與近期時尚編輯整理;',DAY))

    def test_same_host(self):
        self.assertIn('same host',check(NOTES.replace('two.test','one.test'),DAY))

    def test_bad_links_dates_and_missing_proof(self):
        for old,new,label in [('2026-12-01','2026-12-16','source_2_date'),('2026-11-01','unknown','source_1_date'),
                              ('one.test/a','one.test/','source_1_url'),('high neck','','visual_proof'),
                              ('zip','待補','screen_test'),('coat','...','source_1_claim')]:
            self.assertIn(label,check(NOTES.replace(old,new),DAY))
