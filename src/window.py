# window.py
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


from gettext import gettext as _
import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Adw, Gdk, Gtk

from .convertidor import quantities


@Gtk.Template(resource_path='/tech/digiroad/Convertidor/gtk/window.ui')
class ConvertidorWindow(Adw.ApplicationWindow):
    __gtype_name__ = 'Convertidor'

    # structure
    quantities_list = Gtk.Template.Child('quantities-list')

    label_cero = Gtk.Template.Child('label-cero')
    label_uno = Gtk.Template.Child('label-uno')
    label_dos = Gtk.Template.Child('label-dos')
    label_tres = Gtk.Template.Child('label-tres')

    units_cero = Gtk.Template.Child('units-cero')
    units_uno = Gtk.Template.Child('units-uno')
    units_dos = Gtk.Template.Child('units-dos')
    units_tres = Gtk.Template.Child('units-tres')

    # preferences
    pref_dialog = Gtk.Template.Child('pref-dialog')
    pref_theme = Gtk.Template.Child('pref-theme')
    pref_precision = Gtk.Template.Child('pref-precision')
    pref_quantize = Gtk.Template.Child('pref-quantize')
    pref_scientific = Gtk.Template.Child('pref-scientific')

    # other
    overlay = Gtk.Template.Child('overlay')
    buttons_box = Gtk.Template.Child('buttons-box')
    show_extended = Gtk.Template.Child('show-extended')
    show_imperial = Gtk.Template.Child('show-imperial')
    show_legacy = Gtk.Template.Child('show-legacy')
    search_entry = Gtk.Template.Child('search')
    button_search = Gtk.Template.Child('button-search')
    button_reset = Gtk.Template.Child('button-reset')

    # strings to translate
    ts_src = _('Source')
    ts_reset = _('Values have been reset')
    ts_copy = _('Value copied')
    ts_comment = _('Convertidor is a handy, high-precision unit converter.')

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # search on unmodified letter keypress
        controller = Gtk.EventControllerKey()
        controller.set_propagation_phase(Gtk.PropagationPhase.CAPTURE)
        controller.connect('key-pressed', self.on_key_pressed)
        self.add_controller(controller)
        # quantities
        self.quantity_rows = {}
        for q in quantities:
            ar = Adw.ActionRow(name=q, title=quantities[q]['title'])
            icon_name = 'q-' + q + '-symbolic'
            ar.add_prefix(Gtk.Image.new_from_icon_name(icon_name))
            self.quantities_list.append(ar)
            self.quantity_rows[q] = ar

    def on_key_pressed(self, controller, keyval, keycode, state):
        # 'Escape' always closes search
        if keyval == Gdk.KEY_Escape and self.button_search.get_active():
            self.button_search.set_active(False)  # emits toggled -> close
            return True
        # ignore keys with modifiers
        blocked = Gdk.ModifierType.CONTROL_MASK
        blocked |= Gdk.ModifierType.ALT_MASK
        blocked |= Gdk.ModifierType.SUPER_MASK
        blocked |= Gdk.ModifierType.HYPER_MASK
        blocked |= Gdk.ModifierType.META_MASK
        if state & blocked:
            return False
        # ignore typing in editable fields
        if isinstance(self.get_focus(), Gtk.Editable):
            return False
        char = chr(Gdk.keyval_to_unicode(keyval))
        if not char.isalpha():
            return False
        if not self.button_search.get_active():
            self.button_search.set_active(True)  # shows entry, grabs focus
        else:
            self.search_entry.grab_focus()
        self.search_entry.set_text(char)
        self.search_entry.set_position(-1)
        return True  # the key is consumed by the search
