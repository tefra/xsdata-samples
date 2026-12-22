from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.encumbrance_enumeration import EncumbranceEnumeration
from siri.models.medical_need_enumeration import MedicalNeedEnumeration
from siri.models.mobility_enumeration import MobilityEnumeration
from siri.models.pyschosensory_need_enumeration import (
    PyschosensoryNeedEnumeration,
)

__NAMESPACE__ = "http://www.ifopt.org.uk/acsb"


@dataclass(kw_only=True)
class UserNeedStructure:
    """
    Type for of a specific need.

    :ivar mobility_need: Passenger mobility USER NEED for which
        SUITABILITY is specified.
    :ivar psychosensory_need: Passenger mobility USER NEED for which
        SUITABILITY is specified.
    :ivar medical_need: Passenger medical USER NEED for which
        SUITABILITY is specified.
    :ivar encumbrance_need: Passenger enceumbrance USER NEED for which
        SUITABILITY is specified.
    :ivar excluded: Whether USER NEED is included or excluded. Default
        is 'included'.
    :ivar need_ranking: Relative ranking of USER NEED on a sclae 1-5
    :ivar extensions: Extensions to USETR NEED.
    """

    mobility_need: MobilityEnumeration | None = field(
        default=None,
        metadata={
            "name": "MobilityNeed",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        },
    )
    psychosensory_need: PyschosensoryNeedEnumeration | None = field(
        default=None,
        metadata={
            "name": "PsychosensoryNeed",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        },
    )
    medical_need: MedicalNeedEnumeration | None = field(
        default=None,
        metadata={
            "name": "MedicalNeed",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        },
    )
    encumbrance_need: EncumbranceEnumeration | None = field(
        default=None,
        metadata={
            "name": "EncumbranceNeed",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        },
    )
    excluded: bool | None = field(
        default=None,
        metadata={
            "name": "Excluded",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        },
    )
    need_ranking: int | None = field(
        default=None,
        metadata={
            "name": "NeedRanking",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        },
    )
    extensions: object | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        },
    )
