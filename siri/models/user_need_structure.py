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

    :ivar choice:
    :ivar excluded: Whether USER NEED is included or excluded. Default
        is 'included'.
    :ivar need_ranking: Relative ranking of USER NEED on a sclae 1-5
    :ivar extensions: Extensions to USETR NEED.
    """

    choice: (
        MobilityEnumeration
        | PyschosensoryNeedEnumeration
        | MedicalNeedEnumeration
        | EncumbranceEnumeration
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "MobilityNeed",
                    "type": MobilityEnumeration,
                    "namespace": "http://www.ifopt.org.uk/acsb",
                },
                {
                    "name": "PsychosensoryNeed",
                    "type": PyschosensoryNeedEnumeration,
                    "namespace": "http://www.ifopt.org.uk/acsb",
                },
                {
                    "name": "MedicalNeed",
                    "type": MedicalNeedEnumeration,
                    "namespace": "http://www.ifopt.org.uk/acsb",
                },
                {
                    "name": "EncumbranceNeed",
                    "type": EncumbranceEnumeration,
                    "namespace": "http://www.ifopt.org.uk/acsb",
                },
            ),
        }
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
