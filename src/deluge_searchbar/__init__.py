import pkg_resources
from deluge.plugins.init import PluginInitBase


class CorePlugin(PluginInitBase):
    def __init__(self, plugin_name):
        from deluge.plugins.pluginbase import CorePluginBase

        class Core(CorePluginBase):
            def enable(self):
                pass

            def disable(self):
                pass

        self._plugin_cls = Core
        super().__init__(plugin_name)


class WebUIPlugin(PluginInitBase):
    def __init__(self, plugin_name):
        from deluge.plugins.pluginbase import WebPluginBase

        class WebUI(WebPluginBase):
            scripts = [pkg_resources.resource_filename(__name__, 'searchbar.js')]

            def enable(self):
                pass

            def disable(self):
                pass

        self._plugin_cls = WebUI
        super().__init__(plugin_name)
