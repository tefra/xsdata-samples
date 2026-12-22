from __future__ import annotations

from dataclasses import dataclass

from siri.models.facility_request_structure import FacilityRequestStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityRequest(FacilityRequestStructure):
    """
    Requests a list of the Facilities covered by a Producer.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
