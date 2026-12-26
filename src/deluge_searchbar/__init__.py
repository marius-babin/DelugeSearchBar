"""SearchBar plugin: a torrent name search box for the Deluge Web UI."""

# Deluge plugins import their base classes only when they are loaded.
# pylint: disable=import-outside-toplevel
import pkg_resources
from deluge.plugins.init import PluginInitBase


class CorePlugin(PluginInitBase):
    """Entry point for the daemon side of the plugin."""

    def __init__(self, plugin_name):
        from deluge.plugins.pluginbase import CorePluginBase

        class Core(CorePluginBase):
            """The daemon needs no logic of its own."""

            def enable(self):
                pass

            def disable(self):
                pass

        self._plugin_cls = Core
        super().__init__(plugin_name)


class WebUIPlugin(PluginInitBase):
    """Entry point for the Web UI side of the plugin."""

    def __init__(self, plugin_name):
        from deluge.plugins.pluginbase import WebPluginBase

        class WebUI(WebPluginBase):
            """Serves the JavaScript to the Web UI."""

            scripts = [pkg_resources.resource_filename(__name__, 'searchbar.js')]

            def enable(self):
                pass

            def disable(self):
                pass

        self._plugin_cls = WebUI
        super().__init__(plugin_name)
