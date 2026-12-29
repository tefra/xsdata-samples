from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .entity_in_version_structure import VersionedChildStructure
from .multilingual_string import MultilingualString
from .residence_type_enumeration import ResidenceTypeEnumeration
from .topographic_place_ref import TopographicPlaceRef
from .usage_parameter_ref_structure import UsageParameterRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResidentialQualificationVersionStructure(VersionedChildStructure):
    """
    Type for RESIDENTIAL QUALIFICATION.

    Attributes:
        name: Name of RESIDENTIAL QUALIFICATION.
        description: Description of RESIDENTIAL QUALIFICATION.
        parent_ref: Parent USER PROFILE or GROUP TICKET for which this
            specifies the member rules.
        must_reside: Whether the user must reside or must not reside in
            given place.
        topographic_place_ref:
        residence_type: Classification of type of residence required,
            e.g. live, work, study.
        minimum_duration: Minimum period of residency needed to qualify.
    """

    class Meta:
        name = "ResidentialQualification_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parent_ref: UsageParameterRefStructure | None = field(
        default=None,
        metadata={
            "name": "ParentRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    must_reside: bool | None = field(
        default=None,
        metadata={
            "name": "MustReside",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    topographic_place_ref: TopographicPlaceRef | None = field(
        default=None,
        metadata={
            "name": "TopographicPlaceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    residence_type: ResidenceTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "ResidenceType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "live",
        },
    )
    minimum_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinimumDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
