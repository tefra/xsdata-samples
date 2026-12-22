from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.accessibility_limitation_structure import (
    AccessibilityLimitationStructure,
)
from siri.models.extensions_2 import Extensions2
from siri.models.suitability_structure import SuitabilityStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/acsb"


@dataclass(kw_only=True)
class AccessibilityAssessmentStructure:
    """
    Type for Assesment.

    :ivar mobility_impaired_access: Summary indication as to whether the
        component is considered to be accessible or not.
    :ivar limitations: The Limitations that apply to component.
    :ivar suitabilities: The Suitability of the component to meet
        specifc user needs.
    :ivar extensions:
    """

    mobility_impaired_access: bool = field(
        metadata={
            "name": "MobilityImpairedAccess",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        }
    )
    limitations: AccessibilityAssessmentStructure.Limitations | None = field(
        default=None,
        metadata={
            "name": "Limitations",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/acsb",
        },
    )
    suitabilities: AccessibilityAssessmentStructure.Suitabilities | None = (
        field(
            default=None,
            metadata={
                "name": "Suitabilities",
                "type": "Element",
                "namespace": "http://www.ifopt.org.uk/acsb",
            },
        )
    )
    extensions: Extensions2 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.ifopt.org.uk/ifopt",
        },
    )

    @dataclass(kw_only=True)
    class Limitations:
        """
        :ivar accessibility_limitation: The accessibility limitations on
            navigation.
        """

        accessibility_limitation: list[AccessibilityLimitationStructure] = (
            field(
                default_factory=list,
                metadata={
                    "name": "AccessibilityLimitation",
                    "type": "Element",
                    "namespace": "http://www.ifopt.org.uk/acsb",
                    "min_occurs": 1,
                },
            )
        )

    @dataclass(kw_only=True)
    class Suitabilities:
        """
        :ivar suitability: The Suitability of com[onent to meet a
            specifc user need.
        """

        suitability: list[SuitabilityStructure] = field(
            default_factory=list,
            metadata={
                "name": "Suitability",
                "type": "Element",
                "namespace": "http://www.ifopt.org.uk/acsb",
                "min_occurs": 1,
            },
        )
