from __future__ import annotations

from dataclasses import dataclass, field

from .multilingual_string import MultilingualString
from .point_version_structure import PointVersionStructure
from .private_code import PrivateCode
from .type_of_activation_ref import TypeOfActivationRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ActivationPointVersionStructure(PointVersionStructure):
    """
    Type for ACTIVATION POINT.

    Attributes:
        activation_point_number: Identifier of ACTIVATION POINT.
        short_name: Short Name of ACTIVATION POINT.
        private_code: DEPRECATED - use privateCodes. -v2.0
        type_of_activation_ref:
    """

    class Meta:
        name = "ActivationPoint_VersionStructure"

    activation_point_number: str | None = field(
        default=None,
        metadata={
            "name": "ActivationPointNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_activation_ref: TypeOfActivationRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfActivationRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
