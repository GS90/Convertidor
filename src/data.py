# data.py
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
    'arc"second': _(
        "<b>1/60 of an arcminute ( ′ )</b>\n\n"
        'Used for high-precision angular measurements in astronomy, '
        'geodesy, and ballistics. Example: 1′ = 60″.'
    ),
    "arc'minute": _(
        "<b>1/60 of a degree ( ° )</b>\n\n"
        'Commonly used in navigation, cartography, and surveying. '
        "Example: 1° = 60′."
    ),
    'gon': _(
        "<b>1/100 of a right angle</b>\n\n"
        'A full circle contains 400 gon. '
        'Used in engineering and geodesy. '
        "Example: 90° = 100 gon."
    ),
    'degree': _(
        "<b>1/360 of a full rotation</b>\n\n"
        'The most widely used unit for measuring angles.'
    ),
    'radian': _(
        "<b>The standard unit of angle in mathematics and physics</b>\n\n"
        'One radian equals the angle subtended by an arc equal in length to '
        'the radius. A full circle contains 2π ≈ 6.283 radians. '
        'Used in trigonometry, calculus, and physics. '
        "Example: 180° = π rad ≈ 3.14159 rad."
    ),

    # energy
    'wh': _(
        '<b>Watt-hour (Wh)</b>\n'
        '1 Wh = 3600 J (exact)'
    ),
    'eV': _(
        '<b>Exact value since the SI redefinition (2019)</b>\n'
        '1 eV = 1.602176634×10⁻¹⁹ J (exact)'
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
    'ft-lbf': _(
        '<b>Foot-pound force (ft-lbf)</b>\n'
        '1 ft-lbf = 1.3558179483314004 J (exact)'
    ),
    'Btu (th)': _(
        '<b>British thermal unit (thermochemical)</b>\n'
        '1 Btu (th) = 4.184 × 453.59237 × 5/9 = 1054.35026449 J'
    ),
    'Btu (it)': _(
        '<b>British thermal unit (International Table, IT)</b>\n'
        '1 Btu (it) = 1055.05585262 J'
    ),
    'thm (US)': _(
        '<b>Therm (United States)</b>\n'
        '1 thm (US) = 105 480 400 J (exact) = 100 000 Btu (59 °F)'
    ),
    'thm (UK)': _(
        '<b>Therm (United Kingdom)</b>\n'
        '1 thm (UK) = 105 505 585.257348 J ≈ 100 000 Btu'
    ),
    'thm (EC)': _(
        '<b>Therm (European Community)</b>\n'
        '1 thm (EC) = 105 506 000 J ≈ 100 000 Btu'
    ),

    # speed
    'mach-si': _(
        '<b>Speed of sound at the tropopause (standard atmosphere)</b>\n'
        '1 Mach ≈ 295 m/s (~11 km altitude, −56.5 °C). '
        'At sea level it is ≈ 340 m/s (15 °C).'
    ),
    'mach-20c': _(
        '<b>Speed of sound at 20 °C, 1 atm</b>\n'
        '1 Mach ≈ 343.6 m/s. '
        'Compare with Mach (SI) — the speed of sound at the tropopause.'
    ),
    'knot': _(
        '<b>Knot</b>\n'
        '1 kn = 1 nautical mile per hour = 1852 m/h'
    ),
    'cosmic-1': _(
        '<b>Cosmic velocity — first</b>\n'
        '≈ 7.9 km/s — the minimum orbital velocity for a low circular orbit '
        'around Earth (neglecting atmosphere).'
    ),
    'cosmic-2': _(
        '<b>Cosmic velocity — second</b>\n'
        '≈ 11.2 km/s — the escape velocity from the Earth gravity.'
    ),
    'cosmic-3': _(
        '<b>Cosmic velocity — third</b>\n'
        '≈ 16.7 km/s — the minimum launch velocity from Earth '
        'to escape the Solar System.'
    ),
    'earth-vel': _(
        '<b>Earth orbital velocity</b>\n'
        '≈ 29.765 km/s — the mean speed of the Earth orbiting the Sun.'
    ),

    # time
    'month': _(
        '<b>Month (mean calendar)</b>\n'
        '1 month = Year (365 days) / 12 = 30.4167 days. '
        'Decade, century and millennium are based '
        'on the Julian year (365.25 days).'
    ),
    'year-julian': _(
        '<b>Year (Julian)</b>\n'
        '1 y = 365.25 days (exact). Accepted for use with SI in astronomy. '
        'Decade, century and millennium use this year.'
    ),

    # length
    'ls': _(
        '<b>The distance light travels in 1 second</b>\n'
        '1 light-second (ls) = 299 792 458 m'
    ),
    'mil': _(
        '<b>Mil (thou)</b>\n'
        '1 mil = 0.001 inch = 25.4 µm (exact). '
        'Standard unit of length in PCB design and microelectronics '
        'for trace width and copper thickness.'
    ),
    'au': _(
        '<b>Astronomical unit (IAU 2012)</b>\n'
        '1 au = 149 597 870 700 m (exact)'
    ),
    'pc': _(
        '<b>Parsec (IAU 2015)</b>\n'
        '1 pc = 648000/π au (exact, ≈ 3.0857E+16 m) — the distance at which '
        '1 au subtends an angle of 1 arcsecond.'
    ),
    'nmi': _(
        '<b>Nautical mile</b>\n'
        '1 nmi = 1852 m (exact, International Hydrographic Conference, 1929)'
    ),
    'ly': _(
        '<b>Light-year (Julian)</b>\n'
        '1 ly = Julian year × c = 9 460 730 472 580 800 m. '
        'Light-month = 1/12 light-year.'
    ),
    'ft-us': _(
        '<b>US survey foot (deprecated)</b>\n'
        '1 ft (US survey) = 1200/3937 m (exact). '
        'Retired by NIST on January 1, 2023; '
        'differs from the international foot by ≈ 2 ppm.'
    ),

    # power
    'tr': _(
        '<b>Ton of refrigeration</b>\n'
        '1 TR = 12 000 Btu (it) per hour ≈ 3.5 kW of cooling capacity'
    ),
    'hp-metric': _(
        '<b>Horsepower (metric)</b>\n'
        '1 hp = 75 kgf·m/s = 735.49875 W (exact)'
    ),
    'hp-imperial': _(
        '<b>Horsepower (imperial)</b>\n'
        '1 hp = 550 ft·lbf/s = 745.69987158227022 W (exact)'
    ),
    'hp-electric': _(
        '<b>Horsepower (electric)</b>\n'
        '1 hp = 746 W (exact convention)'
    ),
    'hp-boiler': _(
        '<b>Horsepower (boiler)</b>\n'
        '1 hp ≈ 9809.5 W ≈ 33 475 Btu per hour '
        '(steam evaporation convention)'
    ),

    # pressure
    'torr': _(
        '<b>Torr vs mmHg</b>\n'
        '1 Torr = 101 325/760 Pa (exact). '
        'Conventional mmHg = 133.322387415 Pa — '
        'differs from Torr in the 8th digit.'
    ),

    # mass
    'carat': _(
        '<b>Carat (metric)</b>\n'
        '1 ct = 200 mg (exact, since 1907). '
        'Not to be confused with the karat purity of gold.'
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
