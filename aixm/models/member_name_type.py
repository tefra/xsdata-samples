from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_object_type import AbstractObjectType
from aixm.models.character_string_property_type import (
    CharacterStringPropertyType,
)
from aixm.models.type_name_property_type import TypeNamePropertyType

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class MemberNameType(AbstractObjectType):
    """
    A MemberName is a LocalName that references either an attribute slot in
    a record or recordType or an attribute, operation, or association role
    in an object instance or type description in some form of schema.

    The stored value "aName" is the returned value for the "aName()"
    operation.
    """

    class Meta:
        name = "MemberName_Type"

    a_name: CharacterStringPropertyType = field(
        metadata={
            "name": "aName",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gco",
        }
    )
    attribute_type: TypeNamePropertyType = field(
        metadata={
            "name": "attributeType",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gco",
        }
    )
