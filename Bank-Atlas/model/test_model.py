import json
import unittest
from rdflib import Graph
from rdflib.compare import isomorphic
from build import B, ROOT, generate, reviewed_copy


class TestAtlas(unittest.TestCase):
    def setUp(self):
        self.schema = Graph().parse(ROOT / 'schema.ttl', format='turtle')
        self.facts = Graph().parse(ROOT / 'facts.ttl', format='turtle')

    def test_formats_agree(self):
        self.assertTrue(isomorphic(self.schema, Graph().parse(ROOT / 'schema.owl', format='xml')))

    def test_reproducible(self):
        self.assertEqual(generate(self.schema, self.facts),
                         (ROOT.parent / 'Bank-Atlas-Knowledge.txt').read_text(encoding='utf-8'))

    def test_paths(self):
        result = self.facts.query("""
            PREFIX b: <https://example.org/atlas/>
            SELECT DISTINCT ?journey WHERE { ?journey b:requires/b:uses b:S01 }
        """)
        self.assertEqual({r.journey for r in result}, {B.J01, B.J02, B.J03})
        text = generate(self.schema, self.facts).split('SERVICE Document Proof')[0]
        self.assertEqual(text.count('DOCUMENTED |'), 3)
        self.assertIn('PROPOSED ONLY | Cards | Replace a damaged card [J04]', text)
        self.assertIn('Current service owner: Identity Platform [T01]', text)

    def test_promotion_in_memory_only(self):
        self.facts.remove((B.P04, B.candidateService, B.S01))
        self.facts.add((B.P04, B.uses, B.S01))
        text = generate(self.schema, self.facts).split('SERVICE Document Proof')[0]
        self.assertEqual(text.count('DOCUMENTED |'), 4)
        self.assertNotIn('PROPOSED ONLY', text)

    def test_published_v2(self):
        second = reviewed_copy(self.facts)
        self.assertTrue(isomorphic(second, Graph().parse(ROOT / 'facts-v2.ttl', format='turtle')))
        self.assertEqual(generate(self.schema, second, 'v2'),
                         (ROOT.parent / 'Bank-Atlas-Knowledge-v2.txt').read_text(encoding='utf-8'))
        self.assertEqual(set(self.facts - second), {(B.P04, B.candidateService, B.S01)})
        self.assertEqual(set(second - self.facts), {(B.P04, B.uses, B.S01)})
        with self.assertRaises(ValueError):
            reviewed_copy(second)

    def test_review_scope(self):
        for facts, count in [(self.facts, 3), (reviewed_copy(self.facts), 4)]:
            def upstream(service):
                return {j for proc in facts.subjects(B.uses, service)
                        for j in facts.subjects(B.requires, proc)}
            journeys = upstream(B.S01)
            owners = {facts.value(j, B.journeyOwner) for j in journeys}
            owners.add(facts.value(B.S01, B.serviceOwner))
            self.assertEqual(owners, {B.T01, B.T03, B.T04, B.T05})
            self.assertEqual(len(journeys), count)
            self.assertEqual(upstream(B.S02), {B.J05})
            self.assertEqual(set(facts.subjects(B.requires, B.P01)), {B.J01})

    def test_case_guides_leave_findings_for_the_user(self):
        cases = json.loads((ROOT / 'customer-cases.json').read_text(encoding='utf-8'))
        self.assertEqual([c['id'] for c in cases], ['C01', 'C02', 'C03'])
        for text in [generate(self.schema, self.facts),
                     generate(self.schema, reviewed_copy(self.facts), 'v2')]:
            for case in cases:
                self.assertIn(case['id'] + ' | ' + case['title'], text)
                self.assertIn('Follow-up coordinator: ' + case['owner'], text)
                self.assertNotIn(case['reply'], text)
                self.assertNotIn(case['evidence'], text)
                self.assertEqual(len(case['teams']), 4)
                for team, question, code, finding in case['teams']:
                    self.assertIn(f'[{code}] {team} | {question}', text)
                    self.assertNotIn(finding, text)

    def test_bad_type(self):
        self.facts.add((B.P02, B.uses, B.T04))
        with self.assertRaisesRegex(ValueError, 'Invalid endpoints'):
            generate(self.schema, self.facts)

    def test_two_owners(self):
        self.facts.add((B.S01, B.serviceOwner, B.T02))
        with self.assertRaisesRegex(ValueError, 'Conflicting values'):
            generate(self.schema, self.facts)

    def test_inconsistent_status(self):
        self.facts.add((B.P04, B.uses, B.S01))
        with self.assertRaisesRegex(ValueError, 'Conflicting dependency'):
            generate(self.schema, self.facts)


if __name__ == '__main__':
    unittest.main()
