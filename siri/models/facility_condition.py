from __future__ import annotations

from dataclasses import dataclass

from siri.models.facility_condition_structure import FacilityConditionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class FacilityCondition(FacilityConditionStructure):
    """
    Condition of a Facility that is being monitored.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
