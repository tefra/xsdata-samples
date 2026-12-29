from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString
from .name_of_class import NameOfClass
from .types_of_value_rel_structure import TypesOfValueRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ValueSetVersionStructure(DataManagedObjectStructure):
    """
    Type for a VALUE SET.

    Abstract supertype used to define open classifications of value types.

    Attributes:
        name: Name of Value.
        values: Values in Set.
        class_of_values: Name of Class of Values in Set.
    """

    class Meta:
        name = "ValueSet_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    values: TypesOfValueRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    class_of_values: NameOfClass | None = field(
        default=None,
        metadata={
            "name": "classOfValues",
            "type": "Attribute",
        },
    )
