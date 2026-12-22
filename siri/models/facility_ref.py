from __future__ import annotations

from dataclasses import dataclass

from siri.models.facility_ref_structure import FacilityRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityRef(FacilityRefStructure):
    """
    Reference to a Facility.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
