from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import VersionedChildStructure
from .multilingual_string import MultilingualString
from .name_type_enumeration import NameTypeEnumeration
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AlternativeNameVersionedChildStructure(VersionedChildStructure):
    """
    Type for ALTERNATIVE NAME.

    Attributes:
        named_object_ref: Object for which ALTERNATIVE NAME provides an
            alias. May be omitted if given by context.
        lang: Language of the ALTERNATIVE NAME.
        name_type: Type of Name - fixed value. Default is alias.
        type_of_name: Type of Name - open value.
        name: ALTERNATIVE NAME of the ENTITY.
        short_name: Short Name of the ENTITY.
        abbreviation: Abbreviation of the ENTITY.
        qualifier_name: Additional Qualifier of the ENTITY.
        order: Order of name. -v2.0
    """

    class Meta:
        name = "AlternativeName_VersionedChildStructure"

    named_object_ref: VersionOfObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "NamedObjectRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    lang: str | None = field(
        default=None,
        metadata={
            "name": "Lang",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    name_type: NameTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "NameType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "alias",
        },
    )
    type_of_name: str | None = field(
        default=None,
        metadata={
            "name": "TypeOfName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    name: MultilingualString = field(
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    abbreviation: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Abbreviation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    qualifier_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "QualifierName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
