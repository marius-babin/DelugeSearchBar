# DelugeSearchBar

A small Deluge plugin that adds a search box to the Web UI toolbar, filtering torrents by name.

- Case-insensitive, filters as you type, **Esc** clears.
- Uses Deluge's built-in `name` filter. It only changes which rows are shown.

## Compatibility

Works with Deluge 2.2.0 in the LinuxServer.io Docker image (Python 3.12).
Also tested on a test instance with Python 3.12 and 3.13.
Not tested with other Deluge versions. Web UI only (no desktop GTK UI).
Newer Deluge development versions have changed the plugin format, so a future release may need an update.

## Install (Docker)

The egg must be built with the same Python version Deluge uses, so build it inside the container.
These commands assume the container is named `deluge` and its config is at `/config`.
Run them from the project folder:

```bash
docker cp . deluge:/tmp/searchbar
docker exec deluge python3 /tmp/searchbar/build.py /config/plugins
docker restart deluge
```

Then enable **SearchBar** under **Preferences > Plugins** and reload the page.

## Install a prebuilt egg

Build with the Python version Deluge uses, on any OS. For example, with [uv](https://docs.astral.sh/uv/):

```bash
uv run --python 3.12 build.py
```

Copy the file from `dist/` into Deluge's `plugins` folder and restart Deluge. In Docker:

```bash
docker cp dist/SearchBar-1.0-py3.12.egg deluge:/config/plugins/
docker restart deluge
```

Then enable **SearchBar** under **Preferences > Plugins** and reload the page.

> **Don't use the Web UI's Install button with Deluge 2.2.0.** It can save the file as `[object FileList]`,
> which Deluge won't load. If that happened, delete it:
> `docker exec deluge rm "/config/plugins/[object FileList]"`

## Uninstall

Disable the plugin, then delete `SearchBar-*.egg` from Deluge's `plugins` folder.

## Related work

Built-in Web UI search has been proposed in
[deluge-torrent/deluge#507](https://github.com/deluge-torrent/deluge/pull/507) and
[ymmyk/deluge#1](https://github.com/ymmyk/deluge/pull/1).
This plugin is a separate implementation for use with a released Deluge.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).
