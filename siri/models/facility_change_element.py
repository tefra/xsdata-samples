from __future__ import annotations

from dataclasses import dataclass

from siri.models.facility_change_structure import FacilityChangeStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityChangeElement(FacilityChangeStructure):
    """
    A change to the availability of EQUIPMENT.

    Basic structure defined in the first 1.0 SIRI XSd.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
