# convertidor.py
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
#
# <stuartdonald214@gmail.com> added chain & furlong to length converter,
# helped begin implementing frequency/wavelength conversion.


from decimal import Decimal, DecimalException, localcontext
from gettext import gettext as _

from .data import data


# todo: (terminology) unify "Legacy" vs "Obsolete"


# angle
# area
# digital
# energy
# force
# fuel
# length
# mass
# numbers
# power
# pressure
# speed
# temperature
# time
# volume
# wave

# units: (title, decimal, pattern, ![minor]extended, ![minor]constant)


PI = Decimal(
    '3.1415926535897932384626433832795028841971693993751'
    '058209749445923078164062862089986280348253421170679'
)
SL = Decimal('299792458')  # speed of light in vacuum


quantities = {

    'angle': {
        'title': _('Angle'),
        'pattern': (
            (_('Units of measurement'), ''),
        ),
        'units': (
            (_('Second, ″'), Decimal('1'), 0,
                False, data['arc"second']),
            (_('Minute, ′'), Decimal('60'), 0,
                False, data["arc'minute"]),
            (_('Gradian, gon'), Decimal('3240'), 0,
                False, data['gon']),
            (_('Degree, °'), Decimal('3600'), 0,
                False, data['degree']),
            (_('Radian, rad'), (Decimal('648000'), PI), 0,
                False, data['radian']),
            (_('Milliradian, mrad'), (Decimal('648'), PI), 0),
            #   3600 * 180  = 648000
            # 648000 / 1000 = 648
        ),
    },

    'area': {
        'title': _('Area'),
        'pattern': (
            (_('Metric system'), ''),
            (_('Imperial and US customary systems'), 'imperial'),
        ),
        'units': (
            # Metric system
            (_('Square nanometer, nm^2'), Decimal('1'), 0, True),
            (_('Square micrometer, μm^2'), Decimal('1E+6'), 0, True),
            (_('Square millimeter, mm^2'), Decimal('1E+12'), 0),
            (_('Square centimeter, cm^2'), Decimal('1E+14'), 0),
            (_('Square decimeter, dm^2'), Decimal('1E+16'), 0, True),
            (_('Square meter, m^2'), Decimal('1E+18'), 0),
            (_('Square dekameter, dam^2'), Decimal('1E+20'), 0, True),
            (_('Are, a'), Decimal('1E+20'), 0),
            (_('Square hectometer, hm^2'), Decimal('1E+22'), 0, True),
            (_('Hectare, ha'), Decimal('1E+22'), 0),
            (_('Square kilometer, km^2'), Decimal('1E+24'), 0, True),
            (_('Square astronomical unit, au^2'),
                Decimal('2.237952291797391849E+40'), 0),
            # Imperial and US customary systems
            (_('Square inch, in^2'), Decimal('6.4516E+14'), 1),
            (_('Square foot, ft^2'), Decimal('9.290304E+16'), 1),
            (_('Square foot (US survey), ft^2'),
                (Decimal('1.44E+24'), Decimal('15499969')), 1),
            (_('Square yard, yd^2'), Decimal('8.3612736E+17'), 1),
            (_('Acre, ac'), Decimal('4.0468564224E+21'), 1),
            (_('Acre (US survey), ac'),
                (Decimal('6.27264E+28'), Decimal('15499969')), 1),
            (_('Square mile, mi^2'), Decimal('2.589988110336E+24'), 1),
            (_('Square mile (US survey), mi^2'),
                (Decimal('4.0144896E+31'), Decimal('15499969')), 1),
        ),
    },

    'digital': {
        'title': _('Digital data'),
        'pattern': (
            (_('Decimal bits'), ''),
            (_('Decimal bytes'), ''),
            (_('Binary bytes'), ''),
        ),
        'units': (
            # Decimal bits
            (_('Bit, b'), Decimal('1'), 0),
            (_('Kilobit, Kb'), Decimal('1E+3'), 0),
            (_('Megabit, Mb'), Decimal('1E+6'), 0),
            (_('Gigabit, Gb'), Decimal('1E+9'), 0),
            (_('Terabit, Tb'), Decimal('1E+12'), 0),
            (_('Petabit, Pb'), Decimal('1E+15'), 0, True),
            (_('Exabit, Eb'), Decimal('1E+18'), 0, True),
            # Decimal bytes
            (_('Byte, B'), Decimal('8'), 1),
            (_('Kilobyte, KB'), Decimal('8E+3'), 1),
            (_('Megabyte, MB'), Decimal('8E+6'), 1),
            (_('Gigabyte, GB'), Decimal('8E+9'), 1),
            (_('Terabyte, TB'), Decimal('8E+12'), 1),
            (_('Petabyte, PB'), Decimal('8E+15'), 1, True),
            (_('Exabyte, EB'), Decimal('8E+18'), 1, True),
            # Binary bytes
            (_('Kibibyte, KiB'), Decimal('8192'), 2),
            (_('Mebibyte, MiB'), Decimal('8388608'), 2),
            (_('Gibibyte, GiB'), Decimal('8589934592'), 2),
            (_('Tebibyte, TiB'), Decimal('8796093022208'), 2),
            (_('Pebibyte, PiB'), Decimal('9007199254740992'), 2, True),
            (_('Exbibyte, EiB'), Decimal('9223372036854775808'), 2, True),
        )
    },

    # attention: the base unit is the Joule
    'energy': {
        'title': _('Energy'),
        'pattern': (
            (_('Joule units'), ''),
            (_('Electrical energy'), ''),
            (_('Other energy units'), ''),
            (_('Imperial and US customary systems'), 'imperial'),
        ),
        'units': (
            # Joule units
            (_('Attojoule, aJ'), Decimal('1E-18'), 0, True),
            (_('Nanojoule, nJ'), Decimal('1E-9'), 0, True),
            (_('Microjoule, μJ'), Decimal('1E-6'), 0, True),
            (_('Millijoule, mJ'), Decimal('1E-3'), 0, True),
            (_('Joule, J'), Decimal('1'), 0),  # base unit
            (_('Kilojoule, kJ'), Decimal('1E+3'), 0),
            (_('Megajoule, MJ'), Decimal('1E+6'), 0),
            (_('Gigajoule, GJ'), Decimal('1E+9'), 0, True),
            (_('Terajoule, TJ'), Decimal('1E+12'), 0, True),
            # Electrical energy
            (_('Watt-hour, Wh'),
                Decimal('3.6E+3'), 1, False, data['wh']),
            (_('Kilowatt-hour, kWh'), Decimal('3.6E+6'), 1),
            (_('Megawatt-hour, MWh'), Decimal('3.6E+9'), 1),
            (_('Gigawatt-hour, GWh'), Decimal('3.6E+12'), 1, True),
            # Other energy units
            (_('Electronvolt, eV'),
                Decimal('1.602176634E-19'), 2, False, data['eV']),
            (_('Erg, erg'), Decimal('1E-7'), 2, False, data['erg']),
            (_('Calorie (th), cal'),
                Decimal('4.184'), 2, False, data['cal (th)']),
            (_('Calorie (it), cal'),
                Decimal('4.1868'), 2, False, data['cal (it)']),
            (_('Kilocalorie (th), kcal'), Decimal('4184'), 2),
            (_('Kilocalorie (it), kcal'), Decimal('4186.8'), 2),
            # Imperial and US customary systems
            (_('Foot-poundal, ft-pdl'),
                Decimal('0.0421401100938048'), 3, False, data['ft-pdl']),
            (_('Foot-pound, ft-lbf'),
                Decimal('1.3558179483314004'), 3, False, data['ft-lbf']),
            (_('British thermal unit (th), Btu'),
                (Decimal('9.4891523804E+3'), Decimal('9')), 3, False,
                data['Btu (th)']),
            (_('British thermal unit (it), Btu'),
                Decimal('1055.05585262'), 3, False, data['Btu (it)']),
            (_('Therm (US), thm'),
                Decimal('105480400'), 3, False, data['thm (US)']),
            (_('Therm (UK), thm'),
                Decimal('105505585.257348'), 3, False, data['thm (UK)']),
            (_('Therm (EC), thm'),
                Decimal('105506000'), 3, False, data['thm (EC)']),
        )
    },

    'force': {
        'title': _('Force'),
        'pattern': (
            (_('Newton units'), ''),
            (_('Other force units'), ''),
            (_('Imperial and US customary systems'), 'imperial'),
        ),
        'units': (
            # Newton units
            (_('Attonewton, aN'), Decimal('1'), 0, True),
            (_('Femtonewton, fN'), Decimal('1E+3'), 0, True),
            (_('Piconewton, pN'), Decimal('1E+6'), 0, True),
            (_('Nanonewton, nN'), Decimal('1E+9'), 0, True),
            (_('Micronewton, μN'), Decimal('1E+12'), 0, True),
            (_('Millinewton, mN'), Decimal('1E+15'), 0),
            (_('Centinewton, cN'), Decimal('1E+16'), 0, True),
            (_('Decinewton, dN'), Decimal('1E+17'), 0, True),
            (_('Newton, N'), Decimal('1E+18'), 0),
            (_('Decanewton, daN'), Decimal('1E+19'), 0, True),
            (_('Hectonewton, hN'), Decimal('1E+20'), 0, True),
            (_('Kilonewton, kN'), Decimal('1E+21'), 0),
            (_('Meganewton, MN'), Decimal('1E+24'), 0),
            (_('Giganewton, GN'), Decimal('1E+27'), 0, True),
            (_('Teranewton, TN'), Decimal('1E+30'), 0, True),
            (_('Petanewton, PN'), Decimal('1E+33'), 0, True),
            (_('Exanewton, EN'), Decimal('1E+36'), 0, True),
            # Other force units
            (_('Dyne, dyn'), Decimal('1E+13'), 1),
            (_('Kilogram-force, kgf'), Decimal('9.80665E+18'), 1),
            (_('Ton-force (metric), tf'), Decimal('9.80665E+21'), 1),
            # Imperial and US customary systems
            (_('Poundal, pdl'), Decimal('1.38254954376E+17'), 2),
            (_('Pound-force, lbf'), Decimal('4.4482216152605E+18'), 2),
            (_('Kip, kip'), Decimal('4.4482216152605E+21'), 2),
            (_('Ton-force (short), tn.f'), Decimal('8.896443230521E+21'), 2),
            (_('Ton-force (long), lt.f'), Decimal('9.96401641818352E+21'), 2),
        )
    },

    'fuel': {
        'title': _('Fuel consumption'),
        'pattern': (
            (_('Metric system'), ''),
            (_('Imperial and US customary systems'), 'imperial'),
        ),
        'units': (
            # Metric system
            (_('Meter per liter, m/L'), 'm/L', 0),
            (_('Kilometer per liter, km/L'), 'km/L', 0),
            (_('Liters per 100 kilometers, L/100 km'), 'L/100 km', 0),
            # Imperial and US customary systems
            (_('Mile per gallon (US), mpg(us)'), 'mpg(us)', 1),
            (_('Mile per gallon (UK), mpg(uk)'), 'mpg(uk)', 1),
        )
    },

    'length': {
        'title': _('Length'),
        'pattern': (
            (_('Metric system'), ''),
            (_('Imperial and US customary systems'), 'imperial'),
            (_('Nautical units of length'), ''),
            (_('Astronomical distance units'), ''),
        ),
        'units': (
            # Metric system
            (_('Picometer, pm'), Decimal('1'), 0, True),
            (_('Nanometer, nm'), Decimal('1E+3'), 0, True),
            (_('Micrometer, μm'), Decimal('1E+6'), 0),
            (_('Millimeter, mm'), Decimal('1E+9'), 0),
            (_('Centimeter, cm'), Decimal('1E+10'), 0),
            (_('Decimeter, dm'), Decimal('1E+11'), 0, True),
            (_('Meter, m'), Decimal('1E+12'), 0),
            (_('Kilometer, km'), Decimal('1E+15'), 0),
            # Imperial and US customary systems
            (_('Inch, in'), Decimal('2.54E+10'), 1),
            (_('Mil, mil'), Decimal('2.54E+7'), 1, False, data['mil']),
            (_('Inch (US survey), in'),
                (Decimal('1E+14'), Decimal('3937')), 1),
            (_('Foot, ft'), Decimal('3.048E+11'), 1),
            (_('Foot (US survey), ft'),
                (Decimal('1.2E+15'), Decimal('3937')), 1,
                False, data['ft-us']),
            (_('Yard, yd'), Decimal('9.144E+11'), 1),
            (_('Chain, ch'), Decimal('2.01168E+13'), 1),
            (_('Furlong, fur'), Decimal('2.01168E+14'), 1),
            (_('Mile, mi'), Decimal('1.609344E+15'), 1),
            (_('Statute mile (US survey), mi'),
                (Decimal('6.336E+18'), Decimal('3937')), 1),
            # Nautical units of length
            (_('Nautical mile, nmi'), Decimal('1.852E+15'), 2,
                False, data['nmi']),
            # Astronomical distance units
            (_('Light-second, ls'), Decimal('2.99792458E+20'), 3,
                True, data['ls']),
            (_('Light-minute, lm'), Decimal('1.798754748E+22'), 3, True),
            (_('Astronomical unit, au'), Decimal('1.495978707E+23'), 3,
                False, data['au']),
            (_('Light-hour, lh'), Decimal('1.0792528488E+24'), 3, True),
            (_('Light-day, ld'), Decimal('2.59020683712E+25'), 3, True),
            (_('Light-week, lw'), Decimal('1.813144785984E+26'), 3, True),
            (_('Light-month, lmn'),
                (Decimal('9.4607304725808E+27'), Decimal('12')), 3, True),
            (_('Light-year, ly'), Decimal('9.4607304725808E+27'), 3,
                False, data['ly']),
            (_('Parsec, pc'), (Decimal('9.69394202136E+28'), PI), 3,
                False, data['pc']),
        ),
    },

    'mass': {
        'title': _('Weight and Mass'),
        'pattern': (
            (_('Metric system'), ''),
            (_('Imperial and US customary systems'), 'imperial'),
            (_('Masses of celestial bodies'), ''),
            (_('Legacy units'), 'legacy'),
        ),
        'units': (
            # Metric system
            (_('Microgram, μg'), Decimal('1'), 0, True),
            (_('Milligram, mg'), Decimal('1E+3'), 0),
            (_('Carat, ct'), Decimal('2E+5'), 0, False, data['carat']),
            (_('Gram, g'), Decimal('1E+6'), 0),
            (_('Kilogram, kg'), Decimal('1E+9'), 0),
            (_('Tonne, t'), Decimal('1E+12'), 0),
            (_('Kiloton, kt'), Decimal('1E+15'), 0, True),
            # Imperial and US customary systems
            (_('Grain, gr'), Decimal('64798.91'), 1),
            (_('Pennyweight, pwt'), Decimal('1555173.84'), 1),
            (_('Ounce, oz'), Decimal('28349523.125'), 1),
            (_('Pound, lb'), Decimal('453592370'), 1),
            (_('Stone, st'), Decimal('6350293180'), 1),
            (_('Quarter (US), qr'), Decimal('11339809250'), 1),
            (_('Quarter (UK), qr'), Decimal('12700586360'), 1),
            (_('Hundredweight (US, short), cwt'), Decimal('45359237000'), 1),
            (_('Hundredweight (UK, long), cwt'), Decimal('50802345440'), 1),
            (_('Ton (short), ton'), Decimal('907184740000'), 1),
            (_('Ton (long), ton'), Decimal('1016046908800'), 1),
            # Masses of celestial bodies
            (_("Moon mass"), Decimal('7.342E+31'), 2),
            (_("Earth mass"), Decimal('5.9722E+33'), 2),
            (_("Solar mass"), Decimal('1.988416E+39'), 2),
            # Legacy units
            (_('Quintal, q'), Decimal('1E+11'), 3),
        )
    },

    'numbers': {
        'title': _('Numbers'),
        'pattern': (
            (_('Numeral systems'), ''),
        ),
        'units': (
            (_('Decimal'), 'decimal', 0),
            (_('Hexadecimal'), 'hexadecimal', 0),
            (_('Octal'), 'octal', 0),
            (_('Binary'), 'binary', 0),
        )
    },

    'power': {
        'title': _('Power'),
        'pattern': (
            (_('Watt-based units'), ''),
            (_('Other power units'), ''),
            (_('Imperial and US customary systems'), 'imperial'),
            (_('Legacy units'), 'legacy'),
        ),
        'units': (
            # Watt-based units
            (_('Attowatt, aW'), Decimal('1'), 0, True),
            (_('Femtowatt, fW'), Decimal('1E+3'), 0, True),
            (_('Picowatt, pW'), Decimal('1E+6'), 0, True),
            (_('Nanowatt, nW'), Decimal('1E+9'), 0, True),
            (_('Microwatt, µW'), Decimal('1E+12'), 0, True),
            (_('Milliwatt, mW'), Decimal('1E+15'), 0, True),
            (_('Centiwatt, cW'), Decimal('1E+16'), 0, True),
            (_('Deciwatt, dW'), Decimal('1E+17'), 0, True),
            (_('Watt, W'), Decimal('1E+18'), 0),
            (_('Decawatt, daW'), Decimal('1E+19'), 0, True),
            (_('Hectowatt, hW'), Decimal('1E+20'), 0, True),
            (_('Kilowatt, kW'), Decimal('1E+21'), 0),
            (_('Megawatt, MW'), Decimal('1E+24'), 0),
            (_('Gigawatt, GW'), Decimal('1E+27'), 0),
            (_('Terawatt, TW'), Decimal('1E+30'), 0, True),
            (_('Petawatt, PW'), Decimal('1E+33'), 0, True),
            (_('Exawatt, EW'), Decimal('1E+36'), 0, True),
            # Other power units
            (_('Erg per second, erg/s'), Decimal('1E+11'), 1),
            (_('Calorie (it) per hour, cal/h'),
                Decimal('1.163E+15'), 1),
            (_('Calorie (it) per second, cal/s'),
                Decimal('4.1868E+18'), 1),
            # Imperial and US customary systems
            (_('Btu (th) per hour, Btu/h'),
                (Decimal('2.3722880951E+19'), Decimal('81')), 2),
            (_('Foot pound-force per hour, ft-lbf/h'),
                (Decimal('1355817948331400400'), Decimal('3600')), 2),
            (_('Foot pound-force per second, ft-lbf/s'),
                Decimal('1355817948331400400'), 2),
            (_('Ton of refrigeration, TR'),
                (Decimal('1.05505585262E+22'), Decimal('3')), 2,
                False, data['tr']),
            # Legacy units
            (_('Horsepower (metric), hp'), Decimal('73549875E+13'), 3,
                False, data['hp-metric']),
            (_('Horsepower (imperial), hp'),
                Decimal('7.4569987158227022E+20'), 3,
                False, data['hp-imperial']),
            (_('Horsepower (electric), hp'), Decimal('746E+18'), 3,
                False, data['hp-electric']),
            (_('Horsepower (boiler), hp'), Decimal('9.8095E+21'), 3,
                False, data['hp-boiler']),
        )
    },

    'pressure': {
        'title': _('Pressure'),
        'pattern': (
            (_('Pascal units'), ''),
            (_('Other pressure units'), ''),
            (_('Imperial and US customary systems'), 'imperial'),
        ),
        'units': (
            # Pascal units
            (_('Attopascal, aPa'), Decimal('1'), 0, True),
            (_('Femtopascal, fPa'), Decimal('1E+3'), 0, True),
            (_('Picopascal, pPa'), Decimal('1E+6'), 0, True),
            (_('Nanopascal, nPa'), Decimal('1E+9'), 0, True),
            (_('Micropascal, µPa'), Decimal('1E+12'), 0, True),
            (_('Millipascal, mPa'), Decimal('1E+15'), 0, True),
            (_('Centipascal, cPa'), Decimal('1E+16'), 0, True),
            (_('Decipascal, dPa'), Decimal('1E+17'), 0, True),
            (_('Pascal, Pa'), Decimal('1E+18'), 0),
            (_('Decapascal, daPa'), Decimal('1E+19'), 0, True),
            (_('Hectopascal, hPa'), Decimal('1E+20'), 0, True),
            (_('Kilopascal, kPa'), Decimal('1E+21'), 0),
            (_('Megapascal, MPa'), Decimal('1E+24'), 0),
            (_('Gigapascal, GPa'), Decimal('1E+27'), 0),
            (_('Terapascal, TPa'), Decimal('1E+30'), 0, True),
            (_('Petapascal, PPa'), Decimal('1E+33'), 0, True),
            (_('Exapascal, EPa'), Decimal('1E+36'), 0, True),
            # Other pressure units
            (_('Millibar, mbar'), Decimal('1E+20'), 1),
            (_('Millimeter of mercury, mmHg'),
                Decimal('1.33322387415E+20'), 1, False, data['torr']),
            (_('Torr'), (Decimal('1.01325E+23'), Decimal('760')), 1,
                False, data['torr']),
            (_('Atmosphere (technical), at'), Decimal('9.80665E+22'), 1),
            (_('Bar, bar'), Decimal('1E+23'), 1),
            (_('Atmosphere (standard), atm'), Decimal('1.01325E+23'), 1),
            # Imperial and US customary systems
            (_('Inch of mercury (60°F), inHg'), Decimal('3.37685E+21'), 2),
            (_('Inch of mercury (32°F), inHg'), Decimal('3.38638E+21'), 2),
            (_('Pound per square inch, psi'),
                (Decimal('4.4482216152605E+26'), Decimal('64516')), 2),
            (_('Kilopound per square inch, ksi'),
                (Decimal('4.4482216152605E+29'), Decimal('64516')), 2),
        )
    },

    'speed': {
        'title': _('Speed'),
        'pattern': (
            (_('Metric system'), ''),
            (_('Imperial and US customary systems'), 'imperial'),
            (_('Other speed units'), ''),
        ),
        'units': (
            # Metric system
            (_('Millimeter per hour, mm/h'), Decimal('1'), 0, True),
            (_('Millimeter per minute, mm/min'), Decimal('60'), 0, True),
            (_('Millimeter per second, mm/s'), Decimal('3600'), 0, True),
            (_('Centimeter per hour, cm/h'), Decimal('10'), 0, True),
            (_('Centimeter per minute, cm/min'), Decimal('600'), 0, True),
            (_('Centimeter per second, cm/s'), Decimal('36000'), 0, True),
            (_('Meter per hour, m/h'), Decimal('1000'), 0, True),
            (_('Meter per minute, m/min'), Decimal('60000'), 0),
            (_('Meter per second, m/s'), Decimal('3600000'), 0),
            (_('Kilometer per hour, km/h'), Decimal('1000000'), 0),
            (_('Kilometer per minute, km/min'), Decimal('60000000'), 0),
            (_('Kilometer per second, km/s'), Decimal('3600000000'), 0, True),
            # Imperial and US customary systems
            (_('Foot per hour, ft/h'), Decimal('304.8'), 1, True),
            (_('Foot per minute, ft/min'), Decimal('18288'), 1),
            (_('Foot per second, ft/s'), Decimal('1097280'), 1),
            (_('Yard per hour, yd/h'), Decimal('914.4'), 1, True),
            (_('Yard per minute, yd/min'), Decimal('54864'), 1, True),
            (_('Yard per second, yd/s'), Decimal('3291840'), 1),
            (_('Mile per hour, mi/h'), Decimal('1609344'), 1),
            (_('Mile per minute, mi/min'), Decimal('96560640'), 1, True),
            (_('Mile per second, mi/s'), Decimal('5793638400'), 1, True),
            # Other speed units
            (_('Knot, kn'), Decimal('1852000'), 2, False, data['knot']),
            (_('Mach (SI), M'), Decimal('1062167040'), 2,
                False, data['mach-si']),
            (_('Mach (20°C, 1 atm), M'), Decimal('1236960000'), 2,
                False, data['mach-20c']),
            (_('Cosmic velocity - first'), Decimal('28440000000'), 2,
                False, data['cosmic-1']),
            (_('Cosmic velocity - second'), Decimal('40320000000'), 2,
                False, data['cosmic-2']),
            (_('Cosmic velocity - third'), Decimal('60012000000'), 2,
                False, data['cosmic-3']),
            (_("Earth's velocity"), Decimal('107154000000'), 2,
                False, data['earth-vel']),
            (_('Speed of light (vacuum), c'), Decimal('1079252848800000'), 2),
        )
    },

    'temperature': {
        'title': _('Temperature'),
        'pattern': (
            (_('SI system'), ''),
            (_('Imperial and US customary systems'), 'imperial'),
            (_('Legacy units'), 'legacy'),

        ),
        'units': (
            # SI system
            (_('Celsius, °C'), 'celsius', 0),
            (_('Kelvin, K'), 'kelvin', 0),
            # Imperial and US customary systems
            (_('Fahrenheit, °F'), 'fahrenheit', 1),
            (_('Rankine, °R'), 'rankine', 1),
            # Legacy units
            (_('Reaumur, °r'), 'reaumur', 2),
        )
    },

    'time': {
        'title': _('Time'),
        'pattern': (
            (_('Units of time'), ''),
        ),
        'units': (
            (_('Attosecond, as'), Decimal('1'), 0, True),
            (_('Femtosecond, fs'), Decimal('1E+3'), 0, True),
            (_('Picosecond, ps'), Decimal('1E+6'), 0, True),
            (_('Nanosecond, ns'), Decimal('1E+9'), 0),
            (_('Microsecond, μs'), Decimal('1E+12'), 0),
            (_('Millisecond, ms'), Decimal('1E+15'), 0),
            (_('Second, s'), Decimal('1E+18'), 0),
            (_('Minute, min'), Decimal('6E+19'), 0),
            (_('Hour, h'), Decimal('3.6E+21'), 0),
            (_('Day, d'), Decimal('8.64E+22'), 0),
            (_('Week, wk'), Decimal('6.048E+23'), 0),
            (_('Month, mo'), Decimal('2.628E+24'), 0, False, data['month']),
            (_('Year (365 days), y'), Decimal('3.1536E+25'), 0),
            (_('Year (Julian), y'), Decimal('3.15576E+25'), 0,
                False, data['year-julian']),
            (_('Decade'), Decimal('3.15576E+26'), 0),
            (_('Century'), Decimal('3.15576E+27'), 0),
            (_('Millennium'), Decimal('3.15576E+28'), 0),
        )
    },

    'volume': {
        'title': _('Volume'),
        'pattern': (
            (_('Metric system'), ''),
            (_('Imperial and US customary systems'), 'imperial'),
        ),
        'units': (
            # Metric system
            (_('Cubic millimeter, mm^3'), Decimal('1'), 0),
            (_('Cubic centimeter, cm^3'), Decimal('1E+3'), 0),
            (_('Cubic decimeter, dm^3'), Decimal('1E+6'), 0),
            (_('Cubic meter, m^3'), Decimal('1E+9'), 0),
            (_('Cubic kilometer, km^3'), Decimal('1E+18'), 0),
            (_('Milliliter, mL'), Decimal('1E+3'), 0),
            (_('Liter, L'), Decimal('1E+6'), 0),
            # Imperial and US customary systems
            (_('Cubic inch, in^3'), Decimal('16387.064'), 1),
            (_('Cubic foot, ft^3'), Decimal('28316846.592'), 1),
            (_('Cubic yard, yd^3'), Decimal('764554857.984'), 1),
            (_('Cubic mile, mi^3'), Decimal('4168181825440579584'), 1),
            (_('Acre-inch, ac-in'), Decimal('102790153128.96'), 1),
            (_('Acre-foot, ac-ft'), Decimal('1233481837547.52'), 1),
            (_('Acre-foot (US survey), ac-ft'),
                (Decimal('7.527168E+22'), Decimal('61023377953')), 1),
            (_('Fluid ounce, fl oz'), Decimal('28413.0625'), 1),
            (_('Fluid ounce (US liquid), fl oz'), Decimal('29573.5295625'), 1),
            (_('Gill, gi'), Decimal('142065.3125'), 1),
            (_('Gill (US liquid), gi'), Decimal('118294.11825'), 1),
            (_('Pint, pt'), Decimal('568261.25'), 1),
            (_('Pint (US liquid), pt'), Decimal('473176.473'), 1),
            (_('Quart, qt'), Decimal('1136522.5'), 1),
            (_('Quart (US liquid), qt'), Decimal('946352.946'), 1),
            (_('Gallon, gal'), Decimal('4546090'), 1),
            (_('Gallon (US liquid), gal'), Decimal('3785411.784'), 1),
            (_('Barrel, bbl'), Decimal('163659240'), 1),
            (_('Barrel (US liquid), bbl'), Decimal('119240471.196'), 1),
            (_('Barrel (oil), bbl'), Decimal('158987294.928'), 1),
        )
    },

    'wave': {
        'title': _('Frequency\nWavelength'),
        'pattern': (
            (_('Frequency, metric system'), ''),
            (_('Frequency, other units'), ''),
            (_('Wavelength, metric system'), ''),
            (_('Wavelength, imperial and US customary systems'), 'imperial'),
        ),
        'units': (
            # Frequency, metric system
            (_('Attohertz, aHz'), Decimal('1E-18'), 0, True),
            (_('Femtohertz, fHz'), Decimal('1E-15'), 0, True),
            (_('Picohertz, pHz'), Decimal('1E-12'), 0, True),
            (_('Nanohertz, nHz'), Decimal('1E-9'), 0, True),
            (_('Microhertz, µHz'), Decimal('1E-6'), 0, True),
            (_('Millihertz, mHz'), Decimal('1E-3'), 0, True),
            (_('Hertz, Hz'), Decimal('1'), 0),
            (_('Kilohertz, kHz'), Decimal('1E+3'), 0),
            (_('Megahertz, MHz'), Decimal('1E+6'), 0),
            (_('Gigahertz, GHz'), Decimal('1E+9'), 0),
            (_('Terahertz, THz'), Decimal('1E+12'), 0, True),
            (_('Petahertz, PHz'), Decimal('1E+15'), 0, True),
            (_('Exahertz, EHz'), Decimal('1E+18'), 0, True),
            # Frequency, other units
            (_('Degree per second, deg/s'), (Decimal('1'), Decimal('360')), 1),
            (_('Radian per second, rad/s'), (Decimal('0.5'), PI), 1),
            (_('Revolutions per minute, RPM'),
                (Decimal('1'), Decimal('60')), 1, False, data['rpm']),
            (_('Beats per minute, BPM'),
                (Decimal('1'), Decimal('60')), 1, False, data['bpm']),
            # Wavelength, metric system
            (_('Angstrom, Å'), Decimal('1E-10'), 2),
            (_('Wavelength, picometer'), Decimal('1E-12'), 2, True),
            (_('Wavelength, nanometer'), Decimal('1E-9'), 2),
            (_('Wavelength, micrometer'), Decimal('1E-6'), 2),
            (_('Wavelength, millimeter'), Decimal('1E-3'), 2, True),
            (_('Wavelength, centimeter'), Decimal('1E-2'), 2),
            (_('Wavelength, decimeter'), Decimal('0.1'), 2, True),
            (_('Wavelength, meter'), Decimal('1'), 2),
            (_('Wavelength, kilometer'), Decimal('1E+3'), 2, True),
            # Wavelength, imperial and US customary systems
            (_('Wavelength, inch'), Decimal('0.0254'), 3),
            (_('Wavelength, inch (US survey)'),
                (Decimal('100'), Decimal('3937')), 3),
            (_('Wavelength, foot'), Decimal('0.3048'), 3),
            (_('Wavelength, foot (US survey)'),
                (Decimal('1200'), Decimal('3937')), 3),
            (_('Wavelength, yard'), Decimal('0.9144'), 3),
            (_('Wavelength, mile'), Decimal('1609.344'), 3),
        ),
    },

}


# ------------------------------------------------------------------------------


def unit_factor(unit) -> Decimal:
    factor = unit[1]
    if type(factor) is tuple:
        return factor[0] / factor[1]
    return factor


def quantize_value(value: Decimal, quantize: str) -> Decimal:
    try:
        quantized = value.quantize(Decimal(quantize))
        if value == 0 or quantized != 0:
            return quantized
    except DecimalException:
        pass
    return value


def conversion(quantity: str,
               index: int,
               value: Decimal | str,
               precision: int,
               quantize: int,
               scientific: int) -> list | None:

    _quantize = f'{0:.{quantize}f}'

    with localcontext() as ctx:
        ctx.prec = precision
        units = quantities[quantity]['units']
        result = []

        match quantity:

            case 'temperature':
                if type(value) is Decimal:
                    temperature = find_temperature(units[index][1], value)
                    if temperature is None:
                        return None
                    for t in temperature:
                        v = quantize_value(t, _quantize)
                        result.append(str(v.normalize()))

            case 'numbers':
                return convert_numbers(units[index][1], value)

            case 'fuel':
                return convert_fuel(units[index][1], value,
                                    _quantize, scientific)

            case 'wave':
                return convert_wave(index, value, _quantize, scientific)

            case _:
                if not isinstance(value, Decimal):
                    return None
                # to the lowest value
                base_value = value * unit_factor(units[index])
                # unit conversion
                for u in units:
                    v = base_value / unit_factor(u)
                    result.append(value_processing(v, _quantize, scientific))

    return result if len(result) > 0 else None


# ------------------------------------------------------------------------------


def find_temperature(identifier: str, value: Decimal) -> list[Decimal] | None:

    KELVIN_OFFSET = Decimal('273.15')
    RANKINE_OFFSET = Decimal('459.67')
    FRACTION_9_5 = Decimal('9') / Decimal('5')
    FRACTION_5_9 = Decimal('5') / Decimal('9')
    FRACTION_4_5 = Decimal('4') / Decimal('5')
    FRACTION_5_4 = Decimal('5') / Decimal('4')

    match identifier:
        case 'celsius':
            celsius = value
            kelvin = celsius + KELVIN_OFFSET
            fahrenheit = celsius * FRACTION_9_5 + Decimal('32')
            rankine = kelvin * FRACTION_9_5
            reaumur = celsius * FRACTION_4_5

        case 'kelvin':
            kelvin = value
            celsius = kelvin - KELVIN_OFFSET
            fahrenheit = kelvin * FRACTION_9_5 - RANKINE_OFFSET
            rankine = kelvin * FRACTION_9_5
            reaumur = celsius * FRACTION_4_5

        case 'fahrenheit':
            fahrenheit = value
            celsius = (fahrenheit - Decimal('32')) * FRACTION_5_9
            kelvin = celsius + KELVIN_OFFSET
            rankine = fahrenheit + RANKINE_OFFSET
            reaumur = celsius * FRACTION_4_5

        case 'rankine':
            rankine = value
            kelvin = rankine * FRACTION_5_9
            celsius = kelvin - KELVIN_OFFSET
            fahrenheit = rankine - RANKINE_OFFSET
            reaumur = celsius * FRACTION_4_5

        case 'reaumur':
            reaumur = value
            celsius = reaumur * FRACTION_5_4
            kelvin = celsius + KELVIN_OFFSET
            fahrenheit = celsius * FRACTION_9_5 + Decimal('32')
            rankine = fahrenheit + RANKINE_OFFSET

        case _:
            print(f'Error: "{identifier}" unknown identifier')
            return None

    # checking for physically impossible values
    if kelvin < 0 or rankine < 0:
        return None

    # order is important
    return [
        celsius,
        kelvin,
        fahrenheit,
        rankine,
        reaumur,
    ]


# ------------------------------------------------------------------------------


def convert_numbers(identifier: str, value: Decimal | str) -> list[str] | None:

    # important: all return values ​​must be strings

    if type(value) is Decimal:
        value_int = int(value.to_integral_value(rounding='ROUND_HALF_UP'))
        # value_str = representation in the original numeral system
        match identifier:
            case 'decimal': value_str = str(value_int)
            case 'hexadecimal': value_str = format(value_int, 'X')
            case 'octal': value_str = format(value_int, 'o')
            case 'binary': value_str = format(value_int, 'b')
            case _: return None
    elif type(value) is str:
        value_str = value
        try:
            match identifier:
                case 'decimal': value_int = int(value_str, 10)
                case 'hexadecimal': value_int = int(value_str, 16)
                case 'octal': value_int = int(value_str, 8)
                case 'binary': value_int = int(value_str, 2)
                case _: return None
        except ValueError:
            return None
    else:
        return None

    match identifier:
        case 'decimal':
            result = [
                value_str,              # decimal
                format(value_int, 'X'),  # hexadecimal
                format(value_int, 'o'),  # octal
                format(value_int, 'b'),  # binary
            ]
        case 'hexadecimal':
            result = [
                str(value_int),
                value_str,
                format(value_int, 'o'),
                format(value_int, 'b'),
            ]
        case 'octal':
            result = [
                str(value_int),
                format(value_int, 'X'),
                value_str,
                format(value_int, 'b'),
            ]
        case 'binary':
            result = [
                str(value_int),
                format(value_int, 'X'),
                format(value_int, 'o'),
                value_str,
            ]

    return result


def convert_fuel(identifier: str,
                 value: Decimal | str,
                 quantize: str,
                 scientific: int) -> list[str] | None:

    try:
        v = Decimal(str(value))
    except (DecimalException, ValueError) as err:
        print('Error, invalid value: ' + str(err))
        return None

    if v <= 0:
        return ['0'] * len(quantities['fuel']['units'])

    # coefficients
    MPG_US_TO_L100KM = Decimal('235.21458335647424250')
    MPG_UK_TO_L100KM = Decimal('282.48093626943037818')

    # base value
    try:
        match identifier:
            case 'L/100 km': base_value = v
            case 'km/L': base_value = Decimal('100') / v
            case 'm/L': base_value = Decimal('100000') / v
            case 'mpg(us)': base_value = MPG_US_TO_L100KM / v
            case 'mpg(uk)': base_value = MPG_UK_TO_L100KM / v
            case _:
                print('Error: unknown identifier')
                return None
    except DecimalException as err:
        print('Error getting base value: ' + str(err))
        return None

    # conversion in strict order
    try:
        conversions = [
            ('m/L', Decimal('100000') / base_value),
            ('km/L', Decimal('100') / base_value),
            ('L/100 km', base_value),
            ('mpg(us)', MPG_US_TO_L100KM / base_value),
            ('mpg(uk)', MPG_UK_TO_L100KM / base_value),
        ]
        result = []
        for i in conversions:
            result.append(value_processing(i[1], quantize, scientific))
        return result
    except DecimalException as err:
        print('Error during conversion: ' + str(err))
        return None


def convert_wave(index: int,
                 value: Decimal | str,
                 quantize: str,
                 scientific: int) -> list[str] | None:

    try:
        v = Decimal(str(value))
    except (DecimalException, ValueError) as err:
        print('Error, invalid value: ' + str(err))
        return None

    units = quantities['wave']['units']

    if v <= 0:
        return ['0'] * len(units)

    unit = units[index]

    ratio, pattern = unit_factor(unit), unit[2]

    # base value
    if pattern in (0, 1):
        # frequency
        hertz = v * ratio
    else:
        # wavelength
        meters = v * ratio
        hertz = SL / meters

    result = []
    for unit in units:
        ratio, pattern = unit_factor(unit), unit[2]
        if pattern in (0, 1):
            # frequency
            r = hertz / ratio
        else:
            # wavelength
            r = (SL / hertz) / ratio
        result.append(value_processing(r, quantize, scientific))

    return result


# ------------------------------------------------------------------------------


def value_processing(value: Decimal, quantize: str, scientific: int) -> str:
    value = quantize_value(value, quantize).normalize()

    exponent = value.as_tuple().exponent
    digits = len(value.as_tuple().digits)

    if isinstance(exponent, int) and exponent > 0:
        if digits + exponent < scientific:
            if value == value.to_integral_value():  # check
                value = Decimal(int(value))

    return str(value)
