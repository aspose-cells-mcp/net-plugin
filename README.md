# Aspose.Words for .NET extraction plugin

Standalone repository for `aspose.words.net`. This package owns documentation
and API extraction, normalization, semantic chunking, structured symbols, and
its declarative retrieval profile. It has no runtime dependency on the ADCS
engine or another plugin. Python 3.12+ is required; runtime dependencies are
currently standard-library only.

## Local verification

From this repository root:

```sh
python3.12 -m venv .venv
PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -v
```

The source-checkout worker is `python -I worker.py`. It accepts one JSON request
on stdin and writes one JSON response on stdout using `adcs.extraction.v1`.
The worker requires a request; it is not a long-running server.

The package also exposes `adcs-words-net-extract` and can be installed with
`python -m pip install .`. For now, use the source-checkout deployment for engine
integration so the manifest, retrieval profile, and prepared Gist cache remain
beside the worker. Those assets are not supplied by the Python wheel.

## Source checkout layout

`plugin.json` is authoritative for source URLs, branches, prefixes and layouts.
The initial standalone layout is:

```text
sources/
  documentation-current/  # docs: master branch, en/net prefix
  api-reference/          # API: main branch, english/net prefix
  gist-examples.json      # generated, pinned example content
```

Clone source repositories separately; they are not included in this repository.
Manifest source paths are relative to the engine ingestion workspace, not to the
manifest. When using these default paths, select this repository root as the
engine CLI's `--workspace`. Record source revisions and keep source checkouts
clean before submitting queued ingestion jobs.

To prepare documentation Gist examples after cloning sources:

```sh
PYTHONPATH=src .venv/bin/python -m adcs_words_net.gist_examples \
  --source-root sources/documentation-current/en/net \
  --cache sources/gist-examples.json
```

## Register with the engine later

The engine remains unmodified and its catalog remains empty. When ready, add the
absolute path to this repository's `plugin.json` to the engine catalog's
`plugins` array. Run the engine CLI from its own environment, passing:

```text
aspose.words.net --catalog /path/to/engine/config/product-platform-plugins.json
--workspace /path/to/aspose-plugin-words-net
--python /path/to/aspose-plugin-words-net/.venv/bin/python
```

The default validation mode can write engine operation/review metadata in the
workspace. Publication requires a separate explicit `--publish` invocation and
configured runtime stores. Registering a plugin neither clones its sources nor
publishes its data. Configure retrieval-profile serving in the engine separately.

## Ownership and provenance

The initial import preserves the current Words plugin implementation and local
fixes from `aspose-product-platform-words-net-grounding`, based on engine commit
`acde23c`. It excludes `bk/`, archives, source corpora, caches and environments.
This repository starts its own Git history; the original checkout is untouched.
No remote is configured and no plugin registration is performed during separation.

Keep the MIT attribution in LICENSE. See [extraction notes](docs/extraction-notes.md)
for detailed behavior and regression background. Those notes preserve historical
setup examples; use this README and the manifest for current paths.
