from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class TypeOfFuelEnumeration(StrEnum):
    """
    Allowed values for TYPE OF FUEL. (since SIRI 2.1).
    """

    PETROL = "petrol"
    DIESEL = "diesel"
    NATURAL_GAS = "naturalGas"
    BIODIESEL = "biodiesel"
    ELECTRICITY = "electricity"
    HYDROGEN = "hydrogen"
    OTHER = "other"
    UNKNOWN = "unknown"
