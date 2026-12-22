from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class CasualtiesStructure:
    """
    Type for Information on casualties.

    :ivar number_of_deaths: Number of fatalities.
    :ivar number_of_injured: Number of injured persons.
    """

    number_of_deaths: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfDeaths",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    number_of_injured: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfInjured",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
