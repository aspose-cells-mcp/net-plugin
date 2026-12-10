"""Canonical namespace spelling from actual Hugo namespace index pages."""
import tempfile
import unittest
from pathlib import Path
from adcs_cells_net.normalized_document import _canonical_namespace_from_source

class CanonicalNamespaceTest(unittest.TestCase):
    def test_source_frontmatter_preserves_case(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for slug, canonical in [
                ('aspose.cells.digitalsignatures', 'Aspose.Cells.DigitalSignatures'),
                ('aspose.cells.ai', 'Aspose.Cells.AI'),
            ]:
                path = root / 'english/net' / slug
                path.mkdir(parents=True)
                (path / '_index.md').write_text(f'---\ntitle: {canonical}\n---\n')
                self.assertEqual(_canonical_namespace_from_source(
                    repo_root=temp, namespace_path=Path('english/net') / slug,
                    slug=slug), canonical)

    def test_rejects_mismatched_namespace(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'english/net/aspose.cells.ai'
            path.mkdir(parents=True)
            (path / '_index.md').write_text('---\ntitle: Aspose.Cells.Other\n---\n')
            self.assertIsNone(_canonical_namespace_from_source(
                repo_root=temp, namespace_path=Path('english/net/aspose.cells.ai'),
                slug='aspose.cells.ai'))
