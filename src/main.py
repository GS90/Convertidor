# main.py
#
# Copyright 2025-2026 Golodnikov Sergey
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty
# of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
# See the GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later


from decimal import Decimal, DecimalException
import sys
import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Gtk, Gio, Adw, Gdk

from .convertidor import quantities, conversion, convert_numbers
from .window import ConvertidorWindow


class ConvertidorApplication(Adw.Application):

    def __init__(self, version=''):
        super().__init__(application_id='tech.digiroad.Convertidor',
                         flags=Gio.ApplicationFlags.FLAGS_NONE,
                         resource_base_path='/tech/digiroad/Convertidor')
        self.version, self.initialized = version, False
        self.create_action('quit', lambda *_: self.quit(), ['<primary>q'])
        self.create_action('about', self.about_action, None)
        self.create_action('preferences', self.preferences_action,
                           ['<primary>p'])

    def do_activate(self):
        Gio.Application.do_activate(self)

        self.w = self.props.active_window
        if not self.w:
            self.w = ConvertidorWindow(application=self)

        if self.initialized:
            self.w.present()
            return
        self.initialized = True

        self.pref = Gio.Settings.new('tech.digiroad.Convertidor')

        self.w.set_default_size(self.pref.get_int('width'),
                                self.pref.get_int('height'))
        self.w.present()

        self.w.buttons_box.set_visible(True)
        self.w.search_entry.set_visible(False)
        if self.pref.get_boolean('maximized'):
            self.w.maximize()

        user_theme = self.pref.get_boolean('theme-user')
        if not user_theme:
            theme = self.get_system_color_scheme()
            self.pref.set_int('theme', theme)
            self.update_theme(theme)
        else:
            self.update_theme(self.pref.get_int('theme'))

        self.clipboard = Gdk.Display.get_default().get_clipboard()

        self.css_provider = Gtk.CssProvider()

        self.structure = (
            (self.w.label_cero, self.w.units_cero, []),
            (self.w.label_uno, self.w.units_uno, []),
            (self.w.label_dos, self.w.units_dos, []),
            (self.w.label_tres, self.w.units_tres, []),
        )

        self.filling, self.entries, self.extended = [], [], []
        self.cells = {}

        self.freeze = False
        self.theme_block = False
        self.english_map = None
        self.recent_quantity = (-1, '', [])  # index, key, pattern

        self.w.pref_theme.connect('notify::selected-item', self.theme_change)
        self.w.pref_dialog.connect('closed', self.preferences_save)

        self.w.search_entry.connect('search-changed', self.search_changed)
        self.w.search_entry.connect('stop-search', self.search_stopped)
        self.w.button_search.connect('toggled', self.search_toggled)
        self.w.button_reset.connect('clicked', self.entries_reset_wrapper)

        if self.pref.get_int('theme') == 0:
            err_color = 'color: #660000;}'
        else:
            err_color = 'color: #ff8080;}'
        css = (
            '.hint-constant {'
            'opacity: 0.4; transition: opacity 0.4s;} '
            '.hint-constant:hover {'
            'opacity: 1.0;} '
            '.css-error {'
            f'{err_color}'
        )
        self.set_css(css)

        # displaying extended units of measurement
        self.show_extended = self.pref.get_boolean('extended')
        self.w.show_extended.set_active(self.show_extended)
        self.w.show_extended.connect('toggled', self.state_extended)
        # displaying imperial units of measurement
        self.show_imperial = self.pref.get_boolean('imperial')
        self.w.show_imperial.set_active(self.show_imperial)
        self.w.show_imperial.connect('toggled', self.state_imperial)
        # displaying legacy units of measurement
        self.show_legacy = self.pref.get_boolean('legacy')
        self.w.show_legacy.set_active(self.show_legacy)
        self.w.show_legacy.connect('toggled', self.state_legacy)

        # initialization
        recent_index = self.pref.get_int('quantity')
        recent_ar = self.w.quantities_list.get_row_at_index(recent_index)
        if recent_ar is None:
            recent_index = 0
            self.pref.set_int('quantity', recent_index)
            recent_ar = self.w.quantities_list.get_row_at_index(recent_index)
        self.quantities_choice(None, recent_ar)
        self.w.quantities_list.select_row(recent_ar)
        self.w.quantities_list.connect('row-selected', self.quantities_choice)

    def set_css(self, css: str):
        self.css_provider.load_from_data(css.encode('utf-8'), len(css))
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(),
            self.css_provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION,
        )

    def quantities_choice(self, _, ar):
        index = ar.get_index()
        if index == self.recent_quantity[0]:
            return
        key = ar.get_name()
        self.recent_quantity = (index, key, quantities[key]['pattern'])
        self.pref.set_int('quantity', index)

        # clear
        for element in self.structure:
            for unit in element[2]:
                unit[0].remove(unit[1])
                element[1].remove(unit[0])
            element[2].clear()

        self.filling.clear()
        self.entries.clear()
        self.extended.clear()
        self.cells.clear()
        self.units_unselect_all()

        # fill
        for index, unit in enumerate(quantities[key]['units']):

            header = Gtk.Box(orientation='horizontal', hexpand=True)
            label = Gtk.Label(halign='start', hexpand=True, label=unit[0])
            header.append(label)

            if len(unit) > 4:  # hint, constant
                hint = Gtk.Image.new_from_icon_name('hint-symbolic')
                hint.set_tooltip_markup(unit[4])
                hint.add_css_class('hint-constant')
                header.append(hint)

            cell = Gtk.Box(orientation='vertical', hexpand=True)
            cell.append(header)

            cell.set_margin_top(2)
            cell.set_margin_bottom(2)
            cell.set_margin_start(2)
            cell.set_margin_end(2)

            wrapper = Gtk.Box(margin_top=4)
            wrapper.add_css_class('linked')

            entry = Gtk.Entry(
                hexpand=True,
                input_purpose=(Gtk.InputPurpose.DIGITS if key != 'numbers'
                               else Gtk.InputPurpose.FREE_FORM),
                name=str(index),
                # text='0',
            )
            entry.set_size_request(180, -1)

            increment = Gtk.Button(icon_name='plus-symbolic')
            decrement = Gtk.Button(icon_name='minus-symbolic')
            copy = Gtk.Button(icon_name='copy-symbolic')

            entry.connect('changed', self.entry_changed, key)
            increment.connect('clicked', self.entry_increment, entry)
            decrement.connect('clicked', self.entry_decrement, entry)
            copy.connect('clicked', self.entry_copy, entry)

            wrapper.append(entry)
            wrapper.append(increment)
            wrapper.append(decrement)
            wrapper.append(copy)

            cell.append(wrapper)

            extended = False
            if len(unit) > 3:  # optional parameter, extended
                extended = unit[3]

            self.filling.append((unit[2], cell, wrapper, extended))
            self.entries.append(entry)
            self.cells[index] = cell

        self.fill()
        self.visibility()

    def entries_reset(self, skip_name: str = ''):
        self.freeze = True
        try:
            for i in self.entries:
                if i.get_name() != skip_name:
                    i.set_text('')
        finally:
            self.freeze = False

    def entries_reset_wrapper(self, _):
        self.entries_reset()
        for element in self.structure:
            element[1].unselect_all()
        self.w.overlay.add_toast(Adw.Toast(title=self.w.ts_reset, timeout=2))

    def entry_get(self,
                  entry,
                  quantity=None) -> tuple[Decimal | str, int | None] | None:
        try:
            text = entry.get_text().replace(',', '.').strip()
            if text == '':
                text = '0'
            if quantity == 'numbers':
                return text, None  # don't lose the numeral system
            decimal = Decimal(text)
            exponent = decimal.as_tuple().exponent
            if type(exponent) is not int:
                return None  # inf / nan
            if quantity != 'temperature' and decimal < 0:
                return None  # negative values are not allowed
            return decimal, exponent
        except (DecimalException, ValueError):
            return entry.get_text().strip(), None

    def entry_changed(self, entry, quantity):
        if self.freeze:
            return

        entry_index = entry.get_name()

        value = self.entry_get(entry, quantity)
        if value is None:
            sc = entry.get_style_context()
            if not sc.has_class('css-error'):
                entry.add_css_class('css-error')
            return

        result = conversion(quantity,
                            int(entry_index),
                            value[0],
                            self.pref.get_int('precision'),
                            self.pref.get_int('quantize'),
                            self.pref.get_int('scientific'))

        sc = entry.get_style_context()

        if result is None:
            if not sc.has_class('css-error'):
                entry.add_css_class('css-error')
            return

        if sc.has_class('css-error'):
            entry.remove_css_class('css-error')

        self.freeze = True
        try:
            for i in self.entries:
                index = int(i.get_name())
                if index != int(entry_index):
                    i.set_text(result[index])
                    sc = i.get_style_context()
                    if sc.has_class('css-error'):
                        i.remove_css_class('css-error')
        finally:
            self.freeze = False

    def adjust_entry(self, entry, delta):
        quantity = self.recent_quantity[1]
        value = self.entry_get(entry, quantity)
        if value is not None:
            if quantity == 'numbers':
                index = int(entry.get_name())
                identifier = quantities[quantity]['units'][index][1]
                result = convert_numbers(identifier, value[0])
                if result is None:
                    return
                decimal, exponent = Decimal(result[0]), 0
            else:
                decimal, exponent = value
            if isinstance(decimal, Decimal) and exponent is not None:
                d = decimal + Decimal(str(delta))
                if delta < 0 and quantity != 'temperature':
                    d = Decimal.max(d, Decimal('0'))
                if quantity == 'numbers':
                    result = convert_numbers(identifier, d)
                    if result is None:
                        return
                    d = result[index]
                self.freeze = True
                try:
                    entry.set_text(str(d))
                finally:
                    self.freeze = False
                self.entry_changed(entry, quantity)

    def entry_increment(self, _, entry):
        self.adjust_entry(entry, 1)

    def entry_decrement(self, _, entry):
        self.adjust_entry(entry, -1)

    def entry_copy(self, _, entry):
        self.clipboard.set(entry.get_text())
        self.w.overlay.add_toast(Adw.Toast(title=self.w.ts_copy, timeout=2))

    def fill(self):
        # clear
        for element in self.structure:
            for unit in element[2]:
                element[1].remove(unit[0])
            element[2].clear()
        # fill
        for i in self.filling:
            pattern, cell, wrapper, extended = i
            if extended and not self.show_extended:
                continue
            self.structure[pattern][1].insert(cell, -1)
            self.structure[pattern][2].append((cell, wrapper))

    def visibility(self):
        pattern = [None, None, None, None]  # cero, uno, dos, tres

        for i, j in enumerate(self.recent_quantity[2]):
            if j[1] == 'imperial' and not self.show_imperial:
                pattern[i] = None
            elif j[1] == 'legacy' and not self.show_legacy:
                pattern[i] = None
            else:
                pattern[i] = j[0]

        for i, j in enumerate(pattern):
            if j is not None:
                self.structure[i][0].set_text(j)
                self.structure[i][0].set_visible(True)
                self.structure[i][1].set_visible(True)
            else:
                self.structure[i][0].set_text('')
                self.structure[i][0].set_visible(False)
                self.structure[i][1].set_visible(False)

    def state_extended(self, toggle_button):
        state = toggle_button.get_active()
        self.show_extended = state
        self.pref.set_boolean('extended', state)
        self.fill()

    def state_imperial(self, toggle_button):
        state = toggle_button.get_active()
        self.show_imperial = state
        self.pref.set_boolean('imperial', state)
        self.visibility()

    def state_legacy(self, toggle_button):
        state = toggle_button.get_active()
        self.show_legacy = state
        self.pref.set_boolean('legacy', state)
        self.visibility()

    def search_toggled(self, button):
        if button.get_active():
            self.w.buttons_box.set_visible(False)
            self.w.search_entry.set_visible(True)
            self.w.search_entry.grab_focus()
        else:
            self.w.buttons_box.set_visible(True)
            self.w.search_entry.set_visible(False)
            self.w.search_entry.set_text('')
            self.units_unselect_all()

    def search_stopped(self, _entry):
        self.w.button_search.set_active(False)

    def units_unselect_all(self):
        for flowbox in (
            self.w.units_cero,
            self.w.units_uno,
            self.w.units_dos,
            self.w.units_tres,
        ):
            flowbox.unselect_all()

    def search_changed(self, entry):
        text = entry.get_text().strip().lower().replace('ё', 'е')
        if not text:
            self.units_unselect_all()
            return

        # rank: 0 = starts with the query, 1 = contains the query, 2 = no match
        # ties are broken by the shortest matched name, so exact short unit
        # names win over longer ones; only displayed units are searchable
        # the third element is the matched unit index (-1 for a quantity title)

        best, best_key, best_unit = None, None, -1
        for key in quantities:
            quantity = quantities[key]
            options = [(self.rank(text, quantity['title']),
                        len(quantity['title']), -1)]
            options += [(self.rank(text, unit[0]), len(unit[0]), i)
                        for i, unit in enumerate(quantity['units'])
                        if self.unit_visible(key, unit)]
            option = min(options)
            if best is None or option < best:
                best, best_key, best_unit = option, key, option[2]

        if best is not None and best[0] < 2:
            row = self.w.quantity_rows[best_key]
            if self.w.quantities_list.get_selected_row() is not row:
                self.w.quantities_list.select_row(row)

            if best_unit >= 0:
                # highlight the matched unit as selected
                cell = self.cells.get(best_unit)
                if cell is not None:
                    child = cell.get_parent()
                    if child is not None:
                        child.get_parent().select_child(child)

    def unit_visible(self, key: str, unit) -> bool:
        # mirrors fill() and visibility() display rules
        extended = unit[3] if len(unit) > 3 else False
        if extended and not self.show_extended:
            return False
        flag = quantities[key]['pattern'][unit[2]][1]
        if flag == 'imperial' and not self.show_imperial:
            return False
        if flag == 'legacy' and not self.show_legacy:
            return False
        return True

    def rank(self, text: str, display: str) -> int:
        if not text:
            return 2
        display = display.lower().replace('ё', 'е')
        if display.startswith(text):
            return 0
        if text in display:
            return 1
        rank = 2
        for original in self.english_originals(display):
            original = original.lower().replace('ё', 'е')
            if original.startswith(text):
                return 0
            if text in original:
                rank = 1
        return rank

    def english_originals(self, display: str) -> list:
        if self.english_map is None:
            self.english_map = {}
            try:
                import gettext
                localedir = gettext._localedirs.get('convertidor', '')
                if not localedir:
                    raise FileNotFoundError('localedir is not bound')
                catalog = gettext.translation(
                    'convertidor', localedir)._catalog
                for msgid, msgstr in catalog.items():
                    if not msgid or not isinstance(msgstr, str):
                        continue
                    key = msgstr.lower().replace('ё', 'е')
                    self.english_map.setdefault(key, []).append(msgid)
            except Exception:
                self.english_map = {}
        return self.english_map.get(display, ())

    def about_action(self, *args):
        about = Adw.AboutDialog(
            application_name='Convertidor',
            application_icon='tech.digiroad.Convertidor',
            developer_name='Golodnikov Sergey',
            version=self.version,
            comments=self.w.ts_comment,
            website='https://digiroad.tech',
            developers=['Golodnikov Sergey <nn19051990@gmail.com>'],
            artists=[
                'Golodnikov Sergey <nn19051990@gmail.com>',
                'GNOME Design Team https://welcome.gnome.org/team/design',
            ],
            copyright='Copyright © 2025 Golodnikov Sergey',
            license_type=Gtk.License.GPL_3_0,
        )
        about.add_link((self.w.ts_src), 'https://github.com/GS90/Convertidor')
        about.present(self.props.active_window)

    def preferences_action(self, widget, _):
        self.theme_block = True
        self.w.pref_theme.set_selected(self.pref.get_int('theme'))
        self.theme_block = False
        self.w.pref_precision.set_value(self.pref.get_int('precision'))
        self.w.pref_quantize.set_value(self.pref.get_int('quantize'))
        self.w.pref_scientific.set_value(self.pref.get_int('scientific'))
        self.w.pref_dialog.present(self.props.active_window)

    def preferences_save(self, dialog):
        self.pref.set_int('theme',
                          self.w.pref_theme.get_selected())
        self.pref.set_int('precision',
                          int(self.w.pref_precision.get_value()))
        self.pref.set_int('quantize',
                          int(self.w.pref_quantize.get_value()))
        self.pref.set_int('scientific',
                          int(self.w.pref_scientific.get_value()))

    def create_action(self, name, callback, shortcuts=None):
        action = Gio.SimpleAction.new(name, None)
        action.connect('activate', callback)
        self.add_action(action)
        if shortcuts:
            self.set_accels_for_action(f'app.{name}', shortcuts)

    def theme_change(self, widget, _):
        if self.theme_block:
            return
        self.pref.set_boolean('theme-user', True)
        self.update_theme(widget.get_selected())

    def update_theme(self, value: int):
        style_manager = Adw.StyleManager.get_default()
        if value == 0:
            style_manager.set_color_scheme(Adw.ColorScheme.FORCE_LIGHT)
        else:
            style_manager.set_color_scheme(Adw.ColorScheme.FORCE_DARK)

    def get_system_color_scheme(self) -> int:
        return 1 if Adw.StyleManager.get_default().get_dark() else 0

    def do_shutdown(self):
        if self.w is None:
            Gio.Application.do_shutdown(self)
            return
        if self.w.is_maximized():
            self.pref.set_boolean('maximized', True)
        else:
            self.pref.set_boolean('maximized', False)
            window_size = self.w.get_default_size()
            self.pref.set_int('width', window_size[0])
            self.pref.set_int('height', window_size[1])
        Gio.Application.do_shutdown(self)


def main(version):
    app = ConvertidorApplication(version)
    return app.run(sys.argv)
