"""Cells source compatibility using unmodified upstream Markdown."""
import json
import unittest
from pathlib import Path

from adcs_cells_net.worker import handle

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / 'plugin.json').read_text())


class CellsSourcesTest(unittest.TestCase):
    def extract(self, kind, tail, fixture):
        source = MANIFEST['sources'][kind]
        relative = source['prefix'] + '/' + tail
        return handle(dict(
            contract=MANIFEST['contract'], plugin_id=MANIFEST['plugin_id'],
            product_id=MANIFEST['product_id'], language='net', operation='extract',
            source_kind=kind, repo_id=source['repo_id'], product_family='aspose',
            source_path=relative, relative_repo_path=relative,
            source_prefix=source['prefix'], layout_detection=source['layout'],
            source_revision='fixture', canonical_base_url=source['canonical_base_url'],
            raw_markdown=(ROOT / 'tests/fixtures' / fixture).read_text()))

    def test_workbook_class(self):
        result = self.extract('apiref', 'aspose.cells/workbook/_index.md', 'workbook-real.md')
        symbol = result['symbols'][0]
        self.assertEqual(symbol['member_fqn'], 'Aspose.Cells.Workbook')
        self.assertEqual(symbol['kind'], 'class')
        self.assertEqual(symbol['signature'], 'public class Workbook : IDisposable')
        self.assertEqual(symbol['canonical_url'],
                         'https://reference.aspose.com/cells/net/aspose.cells/workbook/')

    def test_save_overloads(self):
        result = self.extract('apiref', 'aspose.cells/workbook/save/_index.md',
                              'workbook-save-real.md')
        self.assertGreater(len(result['symbols']), 1)
        signatures = set()
        for symbol in result['symbols']:
            self.assertEqual(symbol['member_fqn'], 'Aspose.Cells.Workbook.Save')
            self.assertEqual(symbol['parent_fqn'], 'Aspose.Cells.Workbook')
            self.assertEqual(symbol['kind'], 'method')
            self.assertTrue(symbol['signature'].startswith('public '))
            signatures.add(symbol['signature'])
            for example in symbol['payload']['examples']:
                self.assertNotIn('### See Also', example)
        self.assertIn('public void Save(string fileName, SaveFormat saveFormat)', signatures)

    def test_docs_root(self):
        result = self.extract('docs', '_index.md', 'cells-docs-real.md')
        document = result['normalized_document']['document']
        self.assertEqual(document['product_id'], 'aspose.cells')
        self.assertEqual(document['canonical_url'], 'https://docs.aspose.com/cells/net/')
        self.assertTrue(result['chunk_records'])

    def test_rejects_other_product(self):
        request = json.loads((ROOT / 'examples/extract-request.json').read_text())
        request['product_id'] = 'aspose.words'
        with self.assertRaisesRegex(ValueError, 'scope mismatch'):
            handle(request)
