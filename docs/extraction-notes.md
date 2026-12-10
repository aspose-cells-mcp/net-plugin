# Extraction behavior

## Scope and canonical citations

The manifest selects .NET documentation and API-reference prefixes explicitly. Layout mismatches fail rather than silently ingesting another SDK. Canonical citation bases are `https://docs.aspose.com/cells/net` and `https://reference.aspose.com/cells/net`; local checkout paths are not appended to them.

Front-matter URL overrides are normalized against the platform base or site origin. Unsupported URL schemes and protocol-relative URLs are rejected. Explicit first-heading IDs provide citation anchors; otherwise citations use the page top. Presentation HTML is removed outside code fences while meaningful text and explicit citation anchors are retained.

## API symbols and code examples

Source paths establish symbol identity. Titles, headings, declarations, and namespace index pages restore source-backed .NET casing. Supply `repo_root` for namespace and declaring-type recovery. Legacy requests without source indexes may fall back to path-derived casing.

Signatures come from access-modified declarations outside Examples sections. Examples are extracted separately with language metadata. Constructor identity resolves the declaring type and distinguishes constructors from similarly named members. Regression tests and the full-source constructor audit cover these behaviors.

## Gist examples

Documentation Gist references use a separately prepared, revision-pinned cache. Extraction remains offline and fails on missing or corrupt referenced examples. See [source preparation](source-preparation.md).

## Retrieval profile

The retrieval profile excludes `Aspose.Cells.LowCode`, `Aspose.Cells.GridDesktop`, `Aspose.Cells.GridWeb`, and `Aspose.Cells.GridJs`, including their child namespaces. The engine accepts qualified namespace roots, not wildcard expressions. Exclusions are applied by the engine at retrieval time; extraction retains the source APIs. The initial profile has no query-ranking rules.
