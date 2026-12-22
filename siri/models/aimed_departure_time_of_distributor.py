from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AimedDepartureTimeOfDistributor:
    """
    Planned time at which distributor VEHICLE is scheduled to depart.
    (since SIRI 2.1).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: XmlDateTime = field()
