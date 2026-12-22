from __future__ import annotations

from dataclasses import dataclass

from siri.models.journey_part_info_structure import JourneyPartInfoStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class RelatedJourneyPartStructure(JourneyPartInfoStructure):
    """
    The JOURNEY RELATION refers to this JOURNEY PART. (since SIRI 2.1).
    """
