# constants.py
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


data = {
    # angle
    'arc"second': (
        "<b>1/60 of an arcminute ( ′ )</b>\n\n"
        'Used for high-precision angular measurements in astronomy, '
        'geodesy, and ballistics. Example: 1′ = 60″.'
    ),
    "arc'minute": (
        "<b>1/60 of a degree ( ° )</b>\n\n"
        'Commonly used in navigation, cartography, and surveying. '
        "Example: 1° = 60′."
    ),
    'gon': (
        "<b>1/100 of a right angle</b>\n\n"
        'A full circle contains 400 gon. '
        'Used in engineering and geodesy. '
        "Example: 90° = 100 gon."
    ),
    'degree': (
        "<b>1/360 of a full rotation</b>\n\n"
        'The most widely used unit for measuring angles.'
    ),

    #
    'radian': (
        "<b>The standard unit of angle in mathematics and physics</b>\n\n"
        'One radian equals the angle subtended by an arc equal in length to '
        'the radius. A full circle contains 2Pi ≈ 6.283 radians. '
        'Used in trigonometry, calculus, and physics. '
        "Example: 180° = Pi rad ≈ 3.14159 rad."
    ),
    #

    # energy
    'wh': _(
        '<b>Watt-hour (Wh)</b>\n'
        '1 Wh = 3600 J (exact)'
    ),
    'eV': _(
        '<b>CODATA 2022 recommended value</b>\n'
        '1 eV = 1.602176634x10−19 J'
    ),
    'erg': _(
        '<b>Erg</b>\n'
        '1 erg = 1E-7 J (exact, CGS unit)'
    ),
    'cal (th)': _(
        '<b>Thermochemical calorie</b>\n'
        '1 cal (th) = 4.184 J (exact)'
    ),
    'cal (it)': _(
        '<b>International Table calorie (IT)</b>\n'
        '1 cal (it) = 4.1868 J (exact)'
    ),
    'ft-pdl': _(
        '<b>Foot-poundal</b>\n'
        '1 ft-pdl = 0.0421401100938048 J (exact)'
    ),
    'ft⋅lbf': _(
        '<b>Foot-pound force (ft⋅lbf)</b>\n'
        '1 ft⋅lbf = 1.3558179483314004 J (exact)'
    ),
    'Btu (th)': _(
        '<b>British thermal unit (thermochemical)</b>\n'
        '1 Btu (th) = 1054.3502644383 J'
    ),
    'Btu (it)': _(
        '<b>British thermal unit (International Table, IT)</b>\n'
        '1 Btu (it) = 1055.05585262 J'
    ),
    'thm (US)': _(
        '<b>Therm (United States)</b>\n'
        '1 thm (US) = 100 000 Btu (it) = 105 480 400 J'
    ),
    'thm (EC)': _(
        '<b>Therm (European Community)</b>\n'
        '1 thm (EC) = 100 000 Btu (th) ≈ 105 505 585.257 J'
    ),

    # length
    'ls': _(
        '<b>The distance light travels in 1 second</b>\n'
        '1 light-second (ls) = 299 792 458 m'
    ),
    # wave
    'rpm': _(
        '<b>1 RPM = 1 revolution per minute</b>\n'
        'Used to measure the rotational speed of mechanical parts, '
        'such as an engine crankshaft, a disk, or a fan.'
    ),
    'bpm': _(
        '<b>1 BPM = 1 beat per minute</b>\n'
        'Used to indicate musical tempo or heart rate in medicine.'
    ),
}
