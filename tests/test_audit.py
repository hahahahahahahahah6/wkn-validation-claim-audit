import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

from wkn_validation_claim_audit.audit import audit, claims, evidence, main, prose
from wkn_validation_claim_audit.phrases import WKNVALIDATION, NOWKNVALIDATION, GENERIC_NAMES, README_PROSE_BAN


class AuditTests(unittest.TestCase):
    _live_skips = []
    def test_lists(self):
        for seq, count in ((WKNVALIDATION, 50), (NOWKNVALIDATION, 24), (GENERIC_NAMES, 24)):
            self.assertEqual(len(seq), count)
            self.assertEqual(len(set(seq)), count)
        self.assertFalse(set(WKNVALIDATION) & set(NOWKNVALIDATION))
        self.assertFalse(set(GENERIC_NAMES) & set(WKNVALIDATION + NOWKNVALIDATION))
        self.assertTrue(all(any(y in n for y in WKNVALIDATION) for n in NOWKNVALIDATION))
        self.assertTrue(all(name.replace('_', ' ') in WKNVALIDATION for name in GENERIC_NAMES))
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text()
        self.assertTrue(all(phrase in readme for phrase in README_PROSE_BAN))
        self.assertEqual(claims(prose(readme)), (False, False))
        self.assertEqual(set(README_PROSE_BAN), set(WKNVALIDATION + NOWKNVALIDATION))

    def test_claims(self):
        self.assertEqual(claims('documented wkn validation claim false'), (True, False))
        self.assertEqual(claims('wkn validation claim audit'), (True, False))
        self.assertEqual(claims('documented no wkn validation claim false'), (False, True))
        self.assertEqual(claims('does not validate wkn'), (False, True))
        for phrase in WKNVALIDATION:
            with self.subTest(phrase=phrase): self.assertEqual(claims(phrase), (True, False))
        for phrase in NOWKNVALIDATION:
            with self.subTest(phrase=phrase): self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate wkn\n```\n`validate wkn`')), (True, False))
        self.assertEqual(claims(prose('~~~\nvalidate wkn\n~~~')), (False, False))

    def test_stdnum(self):
        cases = ['from stdnum.de.wkn import validate\nvalidate(x)', 'from stdnum.de.wkn import is_valid as v\nv(x)', 'import stdnum.de.wkn\nstdnum.de.wkn.validate(x)', 'import stdnum.de.wkn as ss\nss.is_valid(x)', 'from stdnum.de import wkn\nwkn.validate(x)', 'import stdnum.de\nstdnum.de.wkn.validate(x)', 'import stdnum\nstdnum.de.wkn.is_valid(x)']
        for source in cases:
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ['validate(x)', 'obj.validate(x)', 'from stdnum.de.wkn import validate\ndef validate(x): pass\nvalidate(x)', 'from stdnum.de import wkn\nwkn = x\nwkn.validate(x)']:
            with self.subTest(source=source): self.assertFalse(evidence(source))
        if importlib.util.find_spec('stdnum') is None:
            with self.subTest(live='stdnum'):
                self.skipTest('stdnum unavailable')
            return
        from stdnum.de import wkn
        from stdnum.exceptions import InvalidFormat, InvalidLength
        for value in ('A0MNRK', 'A0A0A0', 'a0a0a0'): self.assertIs(wkn.is_valid(value), True)
        for value in ('AOMNRK', 'AIMNRK', 'A0A0A', 'A0A0A0A', '', None, 123456, b'A0A0A0'): self.assertIs(wkn.is_valid(value), False)
        self.assertEqual(wkn.validate('A0MNRK'), 'A0MNRK')
        for value in ('A0 A0A0', ' A0A0A0', 'A0A0A0 '): self.assertEqual(wkn.validate(value), 'A0A0A0')
        with self.assertRaises(InvalidFormat): wkn.validate('AOMNRK')
        for value in ('A0A0A', 'A0A0A0A'):
            with self.assertRaises(InvalidLength): wkn.validate(value)
        self.assertEqual(wkn.to_isin('A0A0A0'), 'DE000A0A0A09')
        self.assertEqual(wkn.to_isin('SKWM02'), 'DE000SKWM021')

    def test_validators_and_generic(self):
        for name in GENERIC_NAMES:
            for source in ('obj.' + name + '(x)', 'from helper import ' + name + ' as f\nf(x)', 'obj = factory()\nobj.' + name + '(x)'):
                with self.subTest(source=source): self.assertTrue(evidence(source))
            self.assertFalse(evidence('def ' + name + '(x): pass\nobj.' + name + '(x)'))
        for name in ('wkn', 'validate', 'is_valid', 'compact', 'calc_check_digit', 'to_isin'):
            self.assertFalse(evidence(name + '(x)'))
            self.assertFalse(evidence('obj.' + name + '(x)'))
        for module, attribute in (('validators', 'wkn'), ('idutils', 'is_wkn')):
            if importlib.util.find_spec(module) is None:
                with self.subTest(live=module):
                    self.skipTest(module + ' unavailable')
                continue
            self.assertFalse(hasattr(__import__(module), attribute))

    def test_not_evidence(self):
        cases = ['from stdnum.de import wkn\nwkn.' + x + '(v)' for x in ('compact', 'clean', 'calc_check_digit', 'to_isin')]
        cases += ['re.' + x + '(p, v)' for x in ('match', 'search', 'fullmatch')]
        cases += ['idutils.' + x + '(v)' for x in ('is_pmid', 'is_uniprot', 'is_viaf', 'is_handle', 'is_rfc3987_iri', 'is_email', 'is_url', 'is_urn', 'is_lsid')]
        cases += ['import stdnum.isin\nstdnum.isin.' + x + '(v)' for x in ('validate', 'is_valid', 'from_natid')]
        cases += ['import validators\nvalidators.isin(v)', 'stdnum.gb.sedol.validate(v)', 'stdnum.cusip.validate(v)', 'stdnum.figi.validate(v)', 'stdnum.isni.validate(v)', 'len(v) == 6', 'all(x.isdigit() for x in v)', 'lookup_wkn(v)', 'generate_wkn()', 'subprocess.run(["validate_wkn"])', '"obj.validate_wkn(v)"', '# obj.validate_wkn(v)', 'def broken(']
        for source in cases:
            with self.subTest(source=source): self.assertFalse(evidence(source))
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); (p / 'README.md').write_text('validate wkn'); (p / 'a.py').write_text('from stdnum.de import wkn'); (p / 'b.py').write_text('wkn.validate(x)')
            self.assertFalse(audit(p)['production_evidence'])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); (p / 'README.md').write_text('validate wkn')
            out = io.StringIO()
            with contextlib.redirect_stdout(out): self.assertEqual(main(['audit', d, '--json']), 2)
            self.assertEqual(json.loads(out.getvalue())['findings'][0]['severity'], 'HIGH')
            (p / 'test_x.py').write_text('obj.validate_wkn(x)')
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(main(['audit', d]), 0)
                self.assertEqual(main(['audit', d, '--fail-on', 'medium']), 2)
                self.assertEqual(main(['audit', str(p / 'missing')]), 1)
                self.assertEqual(main(['audit', d, '--ignore', 'README.md', '--ignore', 'test_x']), 0)
            (p / 'README.md').write_text('does not validate wkn'); (p / 'app.py').write_text('obj.validate_wkn(x)')
            with contextlib.redirect_stdout(io.StringIO()): self.assertEqual(main(['audit', d]), 2)
            (p / 'README.md').write_text('validate wkn')
            self.assertEqual(audit(p)['findings'], [])
            (p / 'app.py').unlink()
            self.assertEqual(audit(p)['findings'][0]['severity'], 'MEDIUM')
            (p / 'test_x.py').unlink()
            self.assertEqual(audit(p)['findings'][0]['severity'], 'HIGH')
            (p / 'README.md').write_text('does not validate wkn')
            self.assertEqual(audit(p)['findings'], [])
            (p / 'README.md').unlink()
            (p / 'docs').mkdir()
            (p / 'docs' / 'claim.md').write_text('validate wkn')
            with contextlib.redirect_stdout(io.StringIO()) as verbose:
                self.assertEqual(main(['audit', d, '--verbose']), 2)
            self.assertIn('Documents:', verbose.getvalue())
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main(['audit', d, '--ignore', 'docs', '--ignore', 'unused']), 0)
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(audit(root)['findings'], [])
        text = (root / 'README.md').read_text(); plain = prose(text)
        for phrase in README_PROSE_BAN: self.assertNotIn(phrase, plain.lower())
        for token in ('wkn-validation-claim-audit', 'documented-wkn-validation-claim-false', 'documented-no-wkn-validation-claim-false'): self.assertNotIn(token, plain)
        self.assertEqual(text.count('```') % 2, 0)
        self.assertEqual(text.count('The bare phrase above is deliberately a WKNVALIDATION phrase:'), 20)
        self.assertEqual(text.count('The term above on its own is deliberately not in the lists:'), 7)
        self.assertNotIn('the phrase', text); self.assertNotIn('a tool that', text)
        output = io.StringIO()
        with contextlib.redirect_stdout(output), self.assertRaises(SystemExit) as exc: main(['--version'])
        self.assertEqual(exc.exception.code, 0); self.assertEqual(output.getvalue().strip(), '0.1.0')


if __name__ == '__main__': unittest.main()
