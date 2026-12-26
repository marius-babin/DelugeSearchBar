#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Package the plugin as an egg.

Run with the same Python version that runs Deluge:
    python3 build.py [OUTPUT_DIR]     (default: dist/)
"""

import sys
import zipfile
from pathlib import Path

VERSION = '1.0'
SOURCE = Path(__file__).resolve().parent / 'src'

METADATA = {
    'PKG-INFO': 'Metadata-Version: 1.0\nName: SearchBar\n'
    f'Version: {VERSION}\n'
    'Author: Marius Babin\n'
    'Home-page: https://github.com/marius-babin/DelugeSearchBar\n'
    'License: GPL-3.0-or-later\n',
    'entry_points.txt': '[deluge.plugin.core]\n'
    'SearchBar = deluge_searchbar:CorePlugin\n\n'
    '[deluge.plugin.web]\n'
    'SearchBar = deluge_searchbar:WebUIPlugin\n',
    'top_level.txt': 'deluge_searchbar\n',
    'zip-safe': '\n',
}


def build(out_dir):
    """Write the egg into out_dir.

    Args:
        out_dir (Path): Folder to write the egg to.

    Returns:
        Path: The egg file that was written.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    major, minor = sys.version_info[:2]
    name = f'SearchBar-{VERSION}-py{major}.{minor}.egg'
    with zipfile.ZipFile(out_dir / name, 'w') as egg:
        for path in sorted(SOURCE.rglob('*')):
            if path.suffix in ('.py', '.js'):
                egg.write(path, path.relative_to(SOURCE).as_posix())
        for filename, text in METADATA.items():
            egg.writestr('EGG-INFO/' + filename, text)
    return out_dir / name


if __name__ == '__main__':
    print('Built', build(Path(sys.argv[1] if len(sys.argv) > 1 else 'dist')))
