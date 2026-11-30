# true-level-replication

True Level: Playblast fork of the `replication` object replication library.

The PyPI distribution name is `true-level-replication`.
The import package remains `replication` so the Blender addon can keep its
existing imports:

```python
from replication.interface import session
from replication.repository import Repository
```

## Why this fork exists

The addon needs a transport/runtime variant that includes
`replication/net/__init__.py` and will later carry True Level specific
publication-policy and server-authority changes. For official Blender
extension distribution, bundled wheels must be unmodified wheels downloaded
from PyPI. This fork is therefore published as its own PyPI project and the
addon bundles the published wheel intact.

## Upstream

Upstream project: `replication` by Swann Martinez and contributors.
Upstream homepage: https://gitlab.com/slumber/replication

This fork preserves the GPL-3.0-or-later license and upstream attribution.
See `LICENSE` and `NOTICE.md`.

## Build

From the addon repository root:

```bash
python3 tools/build_replication_fork.py --output dist/pkg01
```

The script builds a valid pure-Python wheel with `RECORD` hashes. Publication
to PyPI is a separate, manual maintainer step.
