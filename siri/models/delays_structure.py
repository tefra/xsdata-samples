from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.delay_band_enumeration import DelayBandEnumeration
from siri.models.delays_type_enum import DelaysTypeEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DelaysStructure:
    """
    Type for easement info.

    :ivar delay_band: Time band into which delay will fall.
    :ivar delay_type: Category of delay.
    :ivar delay: Additional journey time needed to overcome disruption.
    """

    delay_band: DelayBandEnumeration | None = field(
        default=None,
        metadata={
            "name": "DelayBand",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    delay_type: DelaysTypeEnum | None = field(
        default=None,
        metadata={
            "name": "DelayType",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    delay: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "Delay",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_inclusive": XmlDuration("PT0S"),
        },
    )
