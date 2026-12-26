/* Adds a name search box to the toolbar. Only changes which rows are shown. */
Deluge.plugins.SearchBarPlugin = Ext.extend(Deluge.Plugin, {
    name: 'SearchBar',

    onEnable: function () {
        var task = new Ext.util.DelayedTask(function () {
            deluge.ui.update();
        });
        var field = (this.field = new Ext.form.TextField({
            emptyText: 'Search torrents (Esc clears)',
            width: 220,
            enableKeyEvents: true,
            listeners: {
                keyup: function (f, e) {
                    if (e.getKey() == e.ESC) f.setValue('');
                    task.delay(300);
                },
            },
        }));
        var bar = deluge.toolbar;
        var spacer = bar.items.findIndexBy(function (item) {
            return item.isXType('tbfill');
        });
        bar.insert(spacer < 0 ? bar.items.getCount() : spacer, field);
        bar.doLayout();

        /* Add the text to the filters the Web UI already sends to the daemon. */
        var sidebar = deluge.sidebar;
        var original = (this.original = sidebar.getFilterStates);
        sidebar.getFilterStates = function () {
            var states = original.apply(this, arguments) || {};
            var text = field.getValue().trim();
            if (text) states.name = text;
            return states;
        };
    },

    onDisable: function () {
        deluge.sidebar.getFilterStates = this.original;
        deluge.toolbar.remove(this.field, true);
        deluge.toolbar.doLayout();
        deluge.ui.update();
    },
});
Deluge.registerPlugin('SearchBar', Deluge.plugins.SearchBarPlugin);
