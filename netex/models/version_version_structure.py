from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString
from .type_of_version_ref import TypeOfVersionRef
from .version_ref_structure import VersionRefStructure
from .version_status_enumeration import VersionStatusEnumeration
from .version_type_enumeration import VersionTypeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VersionVersionStructure(DataManagedObjectStructure):
    """
    DEPRECATED: Type for a VERSION. -v2.0.

    Attributes:
        start_date: Date of start of VERSION currency.
        end_date: Date of end of VERSION currency. Date is INCLUSIVE.
        status: Status of VERSION.
        description:
        version_type: Version type: Point or Baseline.
        type_of_version_ref:
        derived_from_version_ref: Reference to VERSION from which this
            VERSION was derived.
    """

    class Meta:
        name = "Version_VersionStructure"

    start_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "StartDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "EndDate",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    status: VersionStatusEnumeration | None = field(
        default=None,
        metadata={
            "name": "Status",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "versioned",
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
    version_type: VersionTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "VersionType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "point",
        },
    )
    type_of_version_ref: TypeOfVersionRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfVersionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    derived_from_version_ref: VersionRefStructure | None = field(
        default=None,
        metadata={
            "name": "DerivedFromVersionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
