from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class AltitudeAccuracyEnum1(StrEnum):
    EQUAL_TO_OR_LESS_THAN1_CENTIMETRE = "equalToOrLessThan1Centimetre"
    EQUAL_TO_OR_LESS_THAN2_CENTIMETRES = "equalToOrLessThan2Centimetres"
    EQUAL_TO_OR_LESS_THAN5_CENTIMETRES = "equalToOrLessThan5Centimetres"
    EQUAL_TO_OR_LESS_THAN10_CENTIMETRES = "equalToOrLessThan10Centimetres"
    EQUAL_TO_OR_LESS_THAN20_CENTIMETRES = "equalToOrLessThan20Centimetres"
    EQUAL_TO_OR_LESS_THAN50_CENTIMETRES = "equalToOrLessThan50Centimetres"
    EQUAL_TO_OR_LESS_THAN1_METRE = "equalToOrLessThan1Metre"
    EQUAL_TO_OR_LESS_THAN2_METRES = "equalToOrLessThan2Metres"
    EQUAL_TO_OR_LESS_THAN5_METRES = "equalToOrLessThan5Metres"
    EQUAL_TO_OR_LESS_THAN10_METRES = "equalToOrLessThan10Metres"
    EQUAL_TO_OR_LESS_THAN20_METRES = "equalToOrLessThan20Metres"
    EQUAL_TO_OR_LESS_THAN50_METRES = "equalToOrLessThan50Metres"
    EQUAL_TO_OR_LESS_THAN100_METRES = "equalToOrLessThan100Metres"
    EQUAL_TO_OR_LESS_THAN200_METRES = "equalToOrLessThan200Metres"
    EXTENDED = "_extended"
