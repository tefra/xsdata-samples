from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from enum import Enum, IntEnum, StrEnum
from typing import ForwardRef
from xml.etree.ElementTree import QName

from xsdata.models.datatype import (
    XmlDate,
    XmlDateTime,
    XmlDuration,
    XmlPeriod,
    XmlTime,
)

__NAMESPACE__ = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AgeListSequence1:
    class Meta:
        name = "AgeListSequence"

    age_val: list[str] = field(
        default_factory=list,
        metadata={
            "name": "ageVal",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 1,
            "sequence": 1,
        },
    )
    age_percentage: list[str] = field(
        default_factory=list,
        metadata={
            "name": "agePercentage",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 1,
            "sequence": 1,
        },
    )


@dataclass(kw_only=True)
class AgeList1:
    class Meta:
        name = "AgeList"

    age_value: list[int] = field(
        default_factory=list,
        metadata={
            "name": "ageValue",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class AllElement1:
    class Meta:
        name = "AllElement"

    element1: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    element2: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    element3: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    element4: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    element5: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class AnyAttributeLax1:
    class Meta:
        name = "AnyAttributeLax"

    first_name: str = field(
        metadata={
            "name": "firstName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_name: str = field(
        metadata={
            "name": "lastName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    any_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class AnyAttributeOtherLax1:
    class Meta:
        name = "AnyAttributeOtherLax"

    first_element: str = field(
        metadata={
            "name": "firstElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_element: str = field(
        metadata={
            "name": "lastElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class AnyAttributeOtherSkip1:
    class Meta:
        name = "AnyAttributeOtherSkip"

    first_element: str = field(
        metadata={
            "name": "firstElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_element: str = field(
        metadata={
            "name": "lastElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class AnyAttributeOtherStrict1:
    class Meta:
        name = "AnyAttributeOtherStrict"

    first_element: str = field(
        metadata={
            "name": "firstElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_element: str = field(
        metadata={
            "name": "lastElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    other_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class AnyAttributeSkip1:
    class Meta:
        name = "AnyAttributeSkip"

    first_name: str = field(
        metadata={
            "name": "firstName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_name: str = field(
        metadata={
            "name": "lastName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    any_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class AnyAttributeStrict1:
    class Meta:
        name = "AnyAttributeStrict"

    first_name: str = field(
        metadata={
            "name": "firstName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_name: str = field(
        metadata={
            "name": "lastName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    any_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class AnySimpleTypeAttribute1:
    class Meta:
        name = "AnySimpleTypeAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    any_simple_type: object | None = field(
        default=None,
        metadata={
            "name": "anySimpleType",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class AnyUriattribute1:
    class Meta:
        name = "AnyURIAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    any_uri: str | None = field(
        default=None,
        metadata={
            "name": "anyURI",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ArticleColors1:
    class Meta:
        name = "ArticleColors"

    article_color: list[str] = field(
        default_factory=list,
        metadata={
            "name": "articleColor",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 2,
            "sequence": 1,
        },
    )
    article_contrast: list[str] = field(
        default_factory=list,
        metadata={
            "name": "articleContrast",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 2,
            "sequence": 1,
        },
    )


@dataclass(kw_only=True)
class AttributeDefault1:
    class Meta:
        name = "AttributeDefault"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    defaulted_value: str = field(
        default="theDefaultValue",
        metadata={
            "name": "defaultedValue",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class AttributeFixed1:
    class Meta:
        name = "AttributeFixed"

    fee: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    currency: str = field(
        init=False,
        default="GBP",
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class AttributeFormQualified1:
    class Meta:
        name = "AttributeFormQualified"

    element1: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    element2: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    attribute: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class AttributeFormUnqualified1:
    class Meta:
        name = "AttributeFormUnqualified"

    premium: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class AttributeGroup1:
    class Meta:
        name = "AttributeGroup"

    contract: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class AttributeOptional1:
    class Meta:
        name = "AttributeOptional"

    amount: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    currency: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class AttributeRequired1:
    class Meta:
        name = "AttributeRequired"

    percentage: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    seasonal: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class AttributeTypeReference1:
    class Meta:
        name = "AttributeTypeReference"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    number: Decimal | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "total_digits": 3,
        },
    )


@dataclass(kw_only=True)
class BareVector1:
    class Meta:
        name = "BareVector"

    item1: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    item2: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    item3: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class Base64BinaryAttribute1:
    class Meta:
        name = "Base64BinaryAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    base64_binary: bytes | None = field(
        default=None,
        metadata={
            "name": "base64Binary",
            "type": "Attribute",
            "format": "base64",
        },
    )


class Beatle1(StrEnum):
    JOHN = "John"
    PAUL = "Paul"
    GEORGE = "George"
    STUART = "Stuart"
    PETE = "Pete"
    RINGO = "Ringo"


@dataclass(kw_only=True)
class BlockAll:
    amount: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class BookPublications1:
    class Meta:
        name = "BookPublications"

    pub_date: list[str] = field(
        default_factory=list,
        metadata={
            "name": "pubDate",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 1,
            "sequence": 1,
        },
    )
    pub_isbn: list[str] = field(
        default_factory=list,
        metadata={
            "name": "pubISBN",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 1,
            "sequence": 1,
        },
    )


@dataclass(kw_only=True)
class BooleanAttribute1:
    class Meta:
        name = "BooleanAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    boolean: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ByteAttribute1:
    class Meta:
        name = "ByteAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    byte: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ChoiceChoice1:
    class Meta:
        name = "ChoiceChoice"

    avalue: str | None = field(
        default=None,
        metadata={
            "name": "Avalue",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    bvalue: str | None = field(
        default=None,
        metadata={
            "name": "Bvalue",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    cvalue: str | None = field(
        default=None,
        metadata={
            "name": "Cvalue",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ChoiceElement1:
    class Meta:
        name = "ChoiceElement"

    achoice_element: str | None = field(
        default=None,
        metadata={
            "name": "AChoiceElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    bchoice_element: str | None = field(
        default=None,
        metadata={
            "name": "BChoiceElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ChoiceMaxOccursFinite1:
    class Meta:
        name = "ChoiceMaxOccursFinite"

    choice_a: list[str] = field(
        default_factory=list,
        metadata={
            "name": "choiceA",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "max_occurs": 2,
        },
    )
    choice_b: list[str] = field(
        default_factory=list,
        metadata={
            "name": "choiceB",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "max_occurs": 2,
        },
    )


@dataclass(kw_only=True)
class ChoiceMaxOccursUnbounded1:
    class Meta:
        name = "ChoiceMaxOccursUnbounded"

    choice_a: list[str] = field(
        default_factory=list,
        metadata={
            "name": "choiceA",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    choice_b: list[str] = field(
        default_factory=list,
        metadata={
            "name": "choiceB",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ChoiceMinOccurs01:
    class Meta:
        name = "ChoiceMinOccurs0"

    achoice_min_occurs0: str | None = field(
        default=None,
        metadata={
            "name": "AChoiceMinOccurs0",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    bchoice_min_occurs0: str | None = field(
        default=None,
        metadata={
            "name": "BChoiceMinOccurs0",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ChoiceMinOccursFinite1:
    class Meta:
        name = "ChoiceMinOccursFinite"

    achoice_min_occurs_finite: list[str] = field(
        default_factory=list,
        metadata={
            "name": "AChoiceMinOccursFinite",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 2,
            "max_occurs": 2,
        },
    )
    bchoice_min_occurs_finite: list[str] = field(
        default_factory=list,
        metadata={
            "name": "BChoiceMinOccursFinite",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 2,
            "max_occurs": 2,
        },
    )


@dataclass(kw_only=True)
class ChoiceSequenceType:
    avalue: str | None = field(
        default=None,
        metadata={
            "name": "Avalue",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    bvalue: str | None = field(
        default=None,
        metadata={
            "name": "Bvalue",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    cvalue: str | None = field(
        default=None,
        metadata={
            "name": "Cvalue",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ClientDetails1:
    class Meta:
        name = "ClientDetails"

    forename: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    surname: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    title: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    phone: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    title_attribute: int | None = field(
        default=None,
        metadata={
            "name": "title",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ClientName1:
    class Meta:
        name = "ClientName"

    first_name: str = field(
        metadata={
            "name": "firstName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_name: str = field(
        metadata={
            "name": "lastName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    phone_number: str | None = field(
        default=None,
        metadata={
            "name": "phoneNumber",
            "type": "Attribute",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ColorList1:
    class Meta:
        name = "ColorList"

    color_value: list[str] = field(
        default_factory=list,
        metadata={
            "name": "colorValue",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "max_occurs": 2,
        },
    )


@dataclass(kw_only=True)
class ComplexTypeAll1:
    class Meta:
        name = "ComplexTypeAll"

    name: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    shade: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    length: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    in_stock: int | None = field(
        default=None,
        metadata={
            "name": "inStock",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ComplexTypeAnyAttribute1:
    class Meta:
        name = "ComplexTypeAnyAttribute"

    element1: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    element2: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    any_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class ComplexTypeAttributeBase:
    name: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class ComplexTypeAttribute1:
    class Meta:
        name = "ComplexTypeAttribute"

    premium: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    currency: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ComplexTypeConcrete1:
    class Meta:
        name = "ComplexTypeConcrete"

    premium: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class ComplexTypeOnlyAttributeGroup1:
    class Meta:
        name = "ComplexTypeOnlyAttributeGroup"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ComplexTypeOnlyAttributes1:
    class Meta:
        name = "ComplexTypeOnlyAttributes"

    a1: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    a2: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ComplexTypeSequenceBase:
    name: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class ComplexTypeSequence1:
    class Meta:
        name = "ComplexTypeSequence"

    name: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    shade: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    length: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    in_stock: int | None = field(
        default=None,
        metadata={
            "name": "inStock",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class DateAttribute1:
    class Meta:
        name = "DateAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    date: XmlDate | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class DateTimeAttribute1:
    class Meta:
        name = "DateTimeAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    date_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "dateTime",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class DecimalAttribute1:
    class Meta:
        name = "DecimalAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    decimal: Decimal | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


class DecimalEnumerationType1(Enum):
    VALUE_1000_0001 = "+1000.0001"
    VALUE_1000_0001_1 = Decimal("-1000.0001")
    VALUE_1000_0002 = Decimal("1000.0002")


@dataclass(kw_only=True)
class DoubleAttribute1:
    class Meta:
        name = "DoubleAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    double: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


class DoubleEnumerationType1(StrEnum):
    VALUE_1267_43233_E12 = "1267.43233E12"
    VALUE_7234_34541_E12 = "7234.34541E12"
    VALUE_5733_65565_E12 = "5733.65565E12"


@dataclass(kw_only=True)
class DurationAttribute1:
    class Meta:
        name = "DurationAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    duration: XmlDuration | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class DurationListSequence1:
    class Meta:
        name = "DurationListSequence"

    duration_val: list[str] = field(
        default_factory=list,
        metadata={
            "name": "durationVal",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "sequence": 1,
        },
    )
    duration_percentage: list[str] = field(
        default_factory=list,
        metadata={
            "name": "durationPercentage",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "sequence": 1,
        },
    )


@dataclass(kw_only=True)
class DurationList1:
    class Meta:
        name = "DurationList"

    duration_value: list[int] = field(
        default_factory=list,
        metadata={
            "name": "durationValue",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class Entitiesattribute:
    class Meta:
        name = "ENTITIESAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    entities: str | None = field(
        default=None,
        metadata={
            "name": "ENTITIES",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Entitieselement:
    class Meta:
        name = "ENTITIESElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class Entityattribute:
    class Meta:
        name = "ENTITYAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    entity: str | None = field(
        default=None,
        metadata={
            "name": "ENTITY",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Entityelement:
    class Meta:
        name = "ENTITYElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class ElementDefault1:
    class Meta:
        name = "ElementDefault"

    element: str = field(
        default="default",
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ElementFormQualified1:
    class Meta:
        name = "ElementFormQualified"

    premium: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class ElementFormUnqualified1:
    class Meta:
        name = "ElementFormUnqualified"

    element: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )


@dataclass(kw_only=True)
class ElementGroup1:
    class Meta:
        name = "ElementGroup"

    value1: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    value2: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class ElementMaxOccurs11:
    class Meta:
        name = "ElementMaxOccurs1"

    value: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class ElementMinOccurs01:
    class Meta:
        name = "ElementMinOccurs0"

    first_name: str = field(
        metadata={
            "name": "firstName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    middle_name: str | None = field(
        default=None,
        metadata={
            "name": "middleName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    last_name: str = field(
        metadata={
            "name": "lastName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class ElementMinOccurs11:
    class Meta:
        name = "ElementMinOccurs1"

    element_min_occurs1item: str = field(
        metadata={
            "name": "elementMinOccurs1item",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class ElementMinOccursFinite1:
    class Meta:
        name = "ElementMinOccursFinite"

    element_min_occurs_finiteitem: list[str] = field(
        default_factory=list,
        metadata={
            "name": "elementMinOccursFiniteitem",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 3,
            "max_occurs": 3,
        },
    )


@dataclass(kw_only=True)
class ElementTypeReferenced:
    referenced: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class ExtendedSequenceLaxAnyExtension:
    any_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class ExtendedSequenceLaxOtherExtension:
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class ExtendedSequenceSkipAnyExtension:
    any_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "process_contents": "skip",
        },
    )


@dataclass(kw_only=True)
class ExtendedSequenceSkipOtherExtension:
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
            "process_contents": "skip",
        },
    )


@dataclass(kw_only=True)
class ExtendedSequenceStrictAnyExtension:
    any_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class ExtendedSequenceStrictOtherExtension:
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )


@dataclass(kw_only=True)
class ExtendedSimpleContent1:
    class Meta:
        name = "ExtendedSimpleContent"

    value: str = field()
    attribute: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ExtendedSimpleType1:
    class Meta:
        name = "ExtendedSimpleType"

    value: str = field()


@dataclass(kw_only=True)
class FloatAttribute1:
    class Meta:
        name = "FloatAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    float_value: float | None = field(
        default=None,
        metadata={
            "name": "float",
            "type": "Attribute",
        },
    )


class FloatEnumerationType1(StrEnum):
    VALUE_1267_43233_E12 = "1267.43233E12"
    VALUE_7234_34541_E12 = "7234.34541E12"
    VALUE_5733_65565_E12 = "5733.65565E12"


@dataclass(kw_only=True)
class Fruit1:
    class Meta:
        name = "Fruit"

    apple: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    orange: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    banana: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class GdayAttribute1:
    class Meta:
        name = "GDayAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    g_day: XmlPeriod | None = field(
        default=None,
        metadata={
            "name": "gDay",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class GmonthAttribute1:
    class Meta:
        name = "GMonthAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    g_month: XmlPeriod | None = field(
        default=None,
        metadata={
            "name": "gMonth",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class GmonthDayAttribute1:
    class Meta:
        name = "GMonthDayAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    g_month_day: XmlPeriod | None = field(
        default=None,
        metadata={
            "name": "gMonthDay",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class GyearAttribute1:
    class Meta:
        name = "GYearAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    g_year: XmlPeriod | None = field(
        default=None,
        metadata={
            "name": "gYear",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class GyearMonthAttribute1:
    class Meta:
        name = "GYearMonthAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    g_year_month: XmlPeriod | None = field(
        default=None,
        metadata={
            "name": "gYearMonth",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class GlobalAttribute1:
    class Meta:
        name = "GlobalAttribute"

    global_attribute_element: str = field(
        metadata={
            "name": "globalAttributeElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    global_attribute_attr: str | None = field(
        default=None,
        metadata={
            "name": "globalAttributeAttr",
            "type": "Attribute",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class GlobalComplexTypeEmptyExtension1:
    class Meta:
        name = "GlobalComplexTypeEmptyExtension"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class GlobalComplexTypeExtra:
    premium: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class GlobalComplexType1:
    class Meta:
        name = "GlobalComplexType"

    premium: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


class GlobalSimpleType1(StrEnum):
    FOO = "foo"


@dataclass(kw_only=True)
class HexBinaryAttribute1:
    class Meta:
        name = "HexBinaryAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    hex_binary: bytes | None = field(
        default=None,
        metadata={
            "name": "hexBinary",
            "type": "Attribute",
            "format": "base16",
        },
    )


@dataclass(kw_only=True)
class Idattribute:
    class Meta:
        name = "IDAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "name": "ID",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Idelement:
    class Meta:
        name = "IDElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class Idrefattribute:
    class Meta:
        name = "IDREFAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    idref: str | None = field(
        default=None,
        metadata={
            "name": "IDREF",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Idrefelement:
    class Meta:
        name = "IDREFElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class Idrefsattribute:
    class Meta:
        name = "IDREFSAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    idrefs: list[str] = field(
        default_factory=list,
        metadata={
            "name": "IDREFS",
            "type": "Attribute",
            "tokens": True,
        },
    )


@dataclass(kw_only=True)
class Idrefselement:
    class Meta:
        name = "IDREFSElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: list[str] = field(
        default_factory=list,
        metadata={
            "tokens": True,
        },
    )


@dataclass(kw_only=True)
class IdExample1:
    class Meta:
        name = "IdExample"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    string: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class IntAttribute1:
    class Meta:
        name = "IntAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    int_value: int | None = field(
        default=None,
        metadata={
            "name": "int",
            "type": "Attribute",
        },
    )


class IntEnumerationType1(IntEnum):
    VALUE_2 = 2
    VALUE_3 = 3
    VALUE_5 = 5
    VALUE_7 = 7


@dataclass(kw_only=True)
class IntegerAttribute1:
    class Meta:
        name = "IntegerAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    integer: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


class IntegerEnumerationType1(IntEnum):
    VALUE_4000000 = 4000000
    VALUE_5000000 = 5000000
    VALUE_6000000 = 6000000


@dataclass(kw_only=True)
class InterestOnly:
    years: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    rate: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class ItemColors21:
    class Meta:
        name = "ItemColors2"

    item_color: list[str] = field(
        default_factory=list,
        metadata={
            "name": "itemColor",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 2,
            "max_occurs": 2,
        },
    )


@dataclass(kw_only=True)
class ItemColors1:
    class Meta:
        name = "ItemColors"

    item_color: list[str] = field(
        default_factory=list,
        metadata={
            "name": "itemColor",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 2,
        },
    )


@dataclass(kw_only=True)
class LanguageAttribute1:
    class Meta:
        name = "LanguageAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    language: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


class LanguageEnumerationType1(StrEnum):
    EN = "en"
    EN_US = "en-US"
    FR = "fr"
    DE = "de"
    IT = "it"


@dataclass(kw_only=True)
class LaxExtension:
    target_namespace_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##targetNamespace",
        },
    )


class LocalAttributeSimpleTypeLocalAttribute(StrEnum):
    FIRST = "First"
    SECOND = "Second"
    THIRD = "Third"


@dataclass(kw_only=True)
class LocalElementComplexType1:
    class Meta:
        name = "LocalElementComplexType"

    name: LocalElementComplexType1.Name = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )

    @dataclass(kw_only=True)
    class Name:
        first_name: str = field(
            metadata={
                "name": "firstName",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )
        last_name: str = field(
            metadata={
                "name": "lastName",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


class LocalElementSimpleTypeLocalElement(StrEnum):
    FIRST = "First"
    SECOND = "Second"
    THIRD = "Third"


@dataclass(kw_only=True)
class LongAttribute1:
    class Meta:
        name = "LongAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    long: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


class LongEnumerationType1(IntEnum):
    VALUE_9152052 = 9152052
    VALUE_7816230 = 7816230
    VALUE_7235733 = 7235733


@dataclass(kw_only=True)
class MaxOccurs11:
    class Meta:
        name = "MaxOccurs1"

    value: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class MinOccurs11:
    class Meta:
        name = "MinOccurs1"

    value: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class MixedComplexContent1:
    class Meta:
        name = "MixedComplexContent"

    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "element1",
                    "type": ForwardRef("MixedComplexContent1.Element1"),
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
                {
                    "name": "element2",
                    "type": ForwardRef("MixedComplexContent1.Element2"),
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
                {
                    "name": "element3",
                    "type": ForwardRef("MixedComplexContent1.Element3"),
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class Element1:
        value: str = field()

    @dataclass(kw_only=True)
    class Element2:
        value: str = field()

    @dataclass(kw_only=True)
    class Element3:
        value: str = field()


@dataclass(kw_only=True)
class MixedContentType1:
    class Meta:
        name = "MixedContentType"

    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "elem1",
                    "type": ForwardRef("MixedContentType1.Elem1"),
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
                {
                    "name": "elem2",
                    "type": ForwardRef("MixedContentType1.Elem2"),
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class Elem1:
        value: str = field()

    @dataclass(kw_only=True)
    class Elem2:
        value: str = field()


@dataclass(kw_only=True)
class MyAgeDetails1:
    class Meta:
        name = "MyAgeDetails"

    my_age: int = field(
        metadata={
            "name": "myAge",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class NcnameAttribute:
    class Meta:
        name = "NCNameAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    ncname: str | None = field(
        default=None,
        metadata={
            "name": "NCName",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class NcnameElement:
    class Meta:
        name = "NCNameElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class Nmtokenattribute:
    class Meta:
        name = "NMTOKENAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    nmtoken: str | None = field(
        default=None,
        metadata={
            "name": "NMTOKEN",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Nmtokenelement:
    class Meta:
        name = "NMTOKENElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


class NmtokenenumerationType1(StrEnum):
    TOKEN1 = "token1"
    TOKEN2 = "token2"
    TOKEN3 = "token3"


@dataclass(kw_only=True)
class Nmtokensattribute:
    class Meta:
        name = "NMTOKENSAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    nmtokens: list[str] = field(
        default_factory=list,
        metadata={
            "name": "NMTOKENS",
            "type": "Attribute",
            "tokens": True,
        },
    )


@dataclass(kw_only=True)
class Nmtokenselement:
    class Meta:
        name = "NMTOKENSElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: list[str] = field(
        default_factory=list,
        metadata={
            "tokens": True,
        },
    )


@dataclass(kw_only=True)
class NameAttribute1:
    class Meta:
        name = "NameAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class NameElement:
    class Meta:
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class NegativeIntegerAttribute1:
    class Meta:
        name = "NegativeIntegerAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    negative_integer: int | None = field(
        default=None,
        metadata={
            "name": "negativeInteger",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class NestedItem:
    item: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class NillableMiddleName1:
    class Meta:
        name = "NillableMiddleName"

    first_name: str = field(
        metadata={
            "name": "firstName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    middle_name: str | None = field(
        metadata={
            "name": "middleName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "nillable": True,
        }
    )
    last_name: str = field(
        metadata={
            "name": "lastName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class NillableOptionalMiddleName1:
    class Meta:
        name = "NillableOptionalMiddleName"

    first_name: str = field(
        metadata={
            "name": "firstName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    middle_name: str | None = field(
        default=None,
        metadata={
            "name": "middleName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "nillable": True,
        },
    )
    last_name: str = field(
        metadata={
            "name": "lastName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class NonNegativeIntegerAttribute1:
    class Meta:
        name = "NonNegativeIntegerAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    non_negative_integer: int | None = field(
        default=None,
        metadata={
            "name": "nonNegativeInteger",
            "type": "Attribute",
        },
    )


class NonNegativeIntegerEnumerationType1(IntEnum):
    VALUE_12 = 12
    VALUE_24 = 24
    VALUE_33 = 33


@dataclass(kw_only=True)
class NonPositiveIntegerAttribute1:
    class Meta:
        name = "NonPositiveIntegerAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    non_positive_integer: int | None = field(
        default=None,
        metadata={
            "name": "nonPositiveInteger",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class NormalizedStringAttribute1:
    class Meta:
        name = "NormalizedStringAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    normalized_string: str | None = field(
        default=None,
        metadata={
            "name": "normalizedString",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class NotMixed1:
    class Meta:
        name = "NotMixed"

    not_mixed_element: str = field(
        metadata={
            "name": "notMixedElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class NotNillableElement1:
    class Meta:
        name = "NotNillableElement"

    not_nillable_element: str = field(
        metadata={
            "name": "notNillableElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


class NullEnumerationType1(StrEnum):
    VALUE = ""


@dataclass(kw_only=True)
class Part1:
    class Meta:
        name = "Part"

    number: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class PositiveIntegerAttribute1:
    class Meta:
        name = "PositiveIntegerAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    positive_integer: int | None = field(
        default=None,
        metadata={
            "name": "positiveInteger",
            "type": "Attribute",
        },
    )


class PositiveIntegerEnumerationType1(IntEnum):
    VALUE_12 = 12
    VALUE_24 = 24
    VALUE_33 = 33


class PrecisionDecimalValue(StrEnum):
    NA_N = "NaN"
    INF = "-INF"


@dataclass(kw_only=True)
class Publications1:
    class Meta:
        name = "Publications"

    day: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class QnameAttribute:
    class Meta:
        name = "QNameAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    qname: QName | None = field(
        default=None,
        metadata={
            "name": "QName",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class QnameElement:
    class Meta:
        name = "QNameElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: QName = field()


@dataclass(kw_only=True)
class Repayment:
    years: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    months: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    rate: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class SequenceAnyStrict1:
    class Meta:
        name = "SequenceAnyStrict"

    element1: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    any_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class SequenceChoiceType:
    avalue: str | None = field(
        default=None,
        metadata={
            "name": "Avalue",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    bvalue: str | None = field(
        default=None,
        metadata={
            "name": "Bvalue",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    cvalue: str = field(
        metadata={
            "name": "Cvalue",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class SequenceElement1:
    class Meta:
        name = "SequenceElement"

    element1: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    element2: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    element3: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class SequenceMinOccurs01:
    class Meta:
        name = "SequenceMinOccurs0"

    first_name: str | None = field(
        default=None,
        metadata={
            "name": "firstName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    middle_name: str | None = field(
        default=None,
        metadata={
            "name": "middleName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    last_name: str | None = field(
        default=None,
        metadata={
            "name": "lastName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class SequenceMinOccurs11:
    class Meta:
        name = "SequenceMinOccurs1"

    sequence_min_occurs1item: str = field(
        metadata={
            "name": "sequenceMinOccurs1item",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class SequenceSequenceElement1:
    class Meta:
        name = "SequenceSequenceElement"

    first_name: str = field(
        metadata={
            "name": "firstName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    middle_name: str | None = field(
        default=None,
        metadata={
            "name": "middleName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    last_name: str | None = field(
        default=None,
        metadata={
            "name": "lastName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class SequenceSingleRepeatedElement1:
    class Meta:
        name = "SequenceSingleRepeatedElement"

    element: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class ShortAttribute1:
    class Meta:
        name = "ShortAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    short: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


class ShortEnumerationType1(IntEnum):
    VALUE_7 = 7
    VALUE_11 = 11
    VALUE_13 = 13


@dataclass(kw_only=True)
class SimpleContentAnyAttribute1:
    class Meta:
        name = "SimpleContentAnyAttribute"

    value: str = field()
    any_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class SimpleTypeAttributes1:
    class Meta:
        name = "SimpleTypeAttributes"

    value: str = field()
    a1: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    a2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


class SimpleTypeEnumerationType1(StrEnum):
    ONE = "One"
    TWO = "Two"


@dataclass(kw_only=True)
class SkipExtension:
    target_namespace_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##targetNamespace",
            "process_contents": "skip",
        },
    )


@dataclass(kw_only=True)
class StrictExtension:
    target_namespace_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##targetNamespace",
        },
    )


@dataclass(kw_only=True)
class StringAttribute1:
    class Meta:
        name = "StringAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    string: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Summer1:
    class Meta:
        name = "Summer"

    mnth: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 1,
            "max_occurs": 4,
        },
    )


@dataclass(kw_only=True)
class TimeAttribute1:
    class Meta:
        name = "TimeAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    time: XmlTime | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class TokenAttribute1:
    class Meta:
        name = "TokenAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    token: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


class TokenEnumerationType1(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"


@dataclass(kw_only=True)
class Unique1:
    class Meta:
        name = "Unique"

    character: list[Unique1.Character] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class Character:
        name: list[str] = field(
            default_factory=list,
            metadata={
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                "min_occurs": 1,
            },
        )
        age: str | None = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )


@dataclass(kw_only=True)
class UnsignedByteAttribute1:
    class Meta:
        name = "UnsignedByteAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    unsigned_byte: int | None = field(
        default=None,
        metadata={
            "name": "unsignedByte",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class UnsignedIntAttribute1:
    class Meta:
        name = "UnsignedIntAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    unsigned_int: int | None = field(
        default=None,
        metadata={
            "name": "unsignedInt",
            "type": "Attribute",
        },
    )


class UnsignedIntEnumerationType1(IntEnum):
    VALUE_1111111111 = 1111111111
    VALUE_2222222222 = 2222222222
    VALUE_3333333333 = 3333333333


@dataclass(kw_only=True)
class UnsignedLongAttribute1:
    class Meta:
        name = "UnsignedLongAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    unsigned_long: int | None = field(
        default=None,
        metadata={
            "name": "unsignedLong",
            "type": "Attribute",
        },
    )


class UnsignedLongEnumerationType1(IntEnum):
    VALUE_11111111111111 = 11111111111111
    VALUE_22222222222222 = 22222222222222
    VALUE_33333333333333 = 33333333333333


@dataclass(kw_only=True)
class UnsignedShortAttribute1:
    class Meta:
        name = "UnsignedShortAttribute"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    unsigned_short: int | None = field(
        default=None,
        metadata={
            "name": "unsignedShort",
            "type": "Attribute",
        },
    )


class UnsignedShortEnumerationType1(IntEnum):
    VALUE_1111 = 1111
    VALUE_2222 = 2222
    VALUE_3333 = 3333


@dataclass(kw_only=True)
class Winter1:
    class Meta:
        name = "Winter"

    mnth: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 1,
            "max_occurs": 4,
            "sequence": 1,
        },
    )
    weather: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            "min_occurs": 1,
            "max_occurs": 4,
            "sequence": 1,
        },
    )


@dataclass(kw_only=True)
class AnySimpleTypeElement:
    class Meta:
        name = "anySimpleTypeElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: object | None = field(default=None)


@dataclass(kw_only=True)
class AnyTypeElement:
    class Meta:
        name = "anyTypeElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class AnyUrielement:
    class Meta:
        name = "anyURIElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class AppinfoElement:
    class Meta:
        name = "appinfoElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class Base64BinaryElement:
    class Meta:
        name = "base64BinaryElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: bytes = field(
        metadata={
            "format": "base64",
        }
    )


@dataclass(kw_only=True)
class BooleanElement:
    class Meta:
        name = "booleanElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: bool = field()


@dataclass(kw_only=True)
class ByteElement:
    class Meta:
        name = "byteElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field()


@dataclass(kw_only=True)
class ByteSimpleTypePattern:
    class Meta:
        name = "byteSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"1|2",
        }
    )


@dataclass(kw_only=True)
class DateElement:
    class Meta:
        name = "dateElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: XmlDate = field()


@dataclass(kw_only=True)
class DateSimpleTypePattern:
    class Meta:
        name = "dateSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"[^\-]{4}\-[^\-]{2}\-[^\-]{2}",
        }
    )


@dataclass(kw_only=True)
class DateTimeElement:
    class Meta:
        name = "dateTimeElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: XmlDateTime = field()


@dataclass(kw_only=True)
class DecimalElement:
    class Meta:
        name = "decimalElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: Decimal = field()


@dataclass(kw_only=True)
class DecimalSimpleTypeFractionDigits:
    class Meta:
        name = "decimalSimpleTypeFractionDigits"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: Decimal = field(
        metadata={
            "fraction_digits": 2,
        }
    )


@dataclass(kw_only=True)
class DecimalSimpleTypePattern:
    class Meta:
        name = "decimalSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"\d{4}\.\d{2}",
        }
    )


@dataclass(kw_only=True)
class DecimalSimpleTypeTotalDigits:
    class Meta:
        name = "decimalSimpleTypeTotalDigits"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: Decimal = field(
        metadata={
            "total_digits": 5,
        }
    )


@dataclass(kw_only=True)
class DocumentationElement:
    """
    This is a string Element.
    """

    class Meta:
        name = "documentationElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class DoubleElement:
    class Meta:
        name = "doubleElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: float = field()


@dataclass(kw_only=True)
class DoubleSimpleTypePattern:
    class Meta:
        name = "doubleSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"\d{3}",
        }
    )


@dataclass(kw_only=True)
class DurationElement:
    class Meta:
        name = "durationElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: XmlDuration = field()


@dataclass(kw_only=True)
class ElementEmptyComplexType:
    class Meta:
        name = "elementEmptyComplexType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ElementEmptySequence:
    class Meta:
        name = "elementEmptySequence"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ElementFixed:
    class Meta:
        name = "elementFixed"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(init=False, default="yes")


@dataclass(kw_only=True)
class ExtendedSequenceStrictAnyElement:
    class Meta:
        name = "extendedSequenceStrictAnyElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class FirstName:
    class Meta:
        name = "firstName"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class FloatElement:
    class Meta:
        name = "floatElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: float = field()


@dataclass(kw_only=True)
class FloatSimpleTypePattern:
    class Meta:
        name = "floatSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"\d{3}",
        }
    )


@dataclass(kw_only=True)
class GDayElement:
    class Meta:
        name = "gDayElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: XmlPeriod = field()


@dataclass(kw_only=True)
class GDaySimpleTypePattern:
    class Meta:
        name = "gDaySimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"---01|---11|---31",
        }
    )


@dataclass(kw_only=True)
class GMonthDayElement:
    class Meta:
        name = "gMonthDayElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: XmlPeriod = field()


@dataclass(kw_only=True)
class GMonthDaySimpleTypePattern:
    class Meta:
        name = "gMonthDaySimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"--12-01|--11-01|--10-01",
        }
    )


@dataclass(kw_only=True)
class GMonthElement:
    class Meta:
        name = "gMonthElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: XmlPeriod = field()


@dataclass(kw_only=True)
class GMonthSimpleTypePattern:
    class Meta:
        name = "gMonthSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"--10|--11|--12",
        }
    )


@dataclass(kw_only=True)
class GYearElement:
    class Meta:
        name = "gYearElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: XmlPeriod = field()


@dataclass(kw_only=True)
class GYearMonthElement:
    class Meta:
        name = "gYearMonthElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: XmlPeriod = field()


@dataclass(kw_only=True)
class GYearMonthSimpleTypePattern:
    class Meta:
        name = "gYearMonthSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"2001-12|2002-12|2003-12",
        }
    )


@dataclass(kw_only=True)
class GYearSimpleTypePattern:
    class Meta:
        name = "gYearSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"2008|2009|2010",
        }
    )


class GlobalAttributeSimpleTypeAttrValue(StrEnum):
    VALUE1 = "value1"
    VALUE2 = "value2"
    VALUE3 = "value3"


@dataclass(kw_only=True)
class GlobalElement:
    class Meta:
        name = "globalElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class GlobalElementAbstractSubHead:
    class Meta:
        name = "globalElementAbstractSubHead"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class GlobalElementAll:
    class Meta:
        name = "globalElementAll"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_element_all_a: str = field(
        metadata={
            "name": "globalElementAllA",
            "type": "Element",
        }
    )
    global_element_all_b: str = field(
        metadata={
            "name": "globalElementAllB",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class GlobalElementBlock:
    class Meta:
        name = "globalElementBlock"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class GlobalElementChoice:
    class Meta:
        name = "globalElementChoice"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_element_choice_a: str | None = field(
        default=None,
        metadata={
            "name": "globalElementChoiceA",
            "type": "Element",
        },
    )
    global_element_choice_b: str | None = field(
        default=None,
        metadata={
            "name": "globalElementChoiceB",
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class GlobalElementComplexTypeEmptyExtension:
    class Meta:
        name = "globalElementComplexTypeEmptyExtension"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class GlobalElementComplexTypeSequenceExtension:
    class Meta:
        name = "globalElementComplexTypeSequenceExtension"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class GlobalElementConcrete:
    class Meta:
        name = "globalElementConcrete"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class GlobalElementDefault:
    class Meta:
        name = "globalElementDefault"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(default="theDefaultValue")


@dataclass(kw_only=True)
class GlobalElementFinal:
    class Meta:
        name = "globalElementFinal"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class GlobalElementSequence:
    class Meta:
        name = "globalElementSequence"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    foo: str = field(
        metadata={
            "type": "Element",
        }
    )
    bar: str = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class GlobalElementSequenceAny:
    class Meta:
        name = "globalElementSequenceAny"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "process_contents": "skip",
        },
    )


class GlobalElementSimpleTypeValue(StrEnum):
    VALUE1 = "value1"
    VALUE2 = "value2"
    VALUE3 = "value3"


@dataclass(kw_only=True)
class HexBinaryElement:
    class Meta:
        name = "hexBinaryElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: bytes = field(
        metadata={
            "format": "base16",
        }
    )


@dataclass(kw_only=True)
class IdentifierName:
    class Meta:
        name = "identifierName"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class IntElement:
    class Meta:
        name = "intElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field()


@dataclass(kw_only=True)
class IntSimpleTypePattern:
    class Meta:
        name = "intSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"\d{3}",
        }
    )


@dataclass(kw_only=True)
class IntegerElement:
    class Meta:
        name = "integerElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field()


@dataclass(kw_only=True)
class IntegerSimpleTypePattern:
    class Meta:
        name = "integerSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"[+\-]?([1-9][0-9]*)|0",
        }
    )


@dataclass(kw_only=True)
class LanguageElement:
    class Meta:
        name = "languageElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class LastName:
    class Meta:
        name = "lastName"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class List:
    class Meta:
        name = "list"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: list[str] = field(
        default_factory=list,
        metadata={
            "tokens": True,
        },
    )


@dataclass(kw_only=True)
class LongElement:
    class Meta:
        name = "longElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field()


@dataclass(kw_only=True)
class LongSimpleTypePattern:
    class Meta:
        name = "longSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"\d{3}",
        }
    )


@dataclass(kw_only=True)
class MiddleName:
    class Meta:
        name = "middleName"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class NegativeIntegerElement:
    class Meta:
        name = "negativeIntegerElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field()


@dataclass(kw_only=True)
class NonIdentifierName:
    class Meta:
        name = "non-Identifier-Name"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class NonNegativeIntegerElement:
    class Meta:
        name = "nonNegativeIntegerElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field()


@dataclass(kw_only=True)
class NonNegativeIntegerSimpleTypePattern:
    class Meta:
        name = "nonNegativeIntegerSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"\d{3}",
        }
    )


@dataclass(kw_only=True)
class NonPositiveIntegerElement:
    class Meta:
        name = "nonPositiveIntegerElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field()


@dataclass(kw_only=True)
class NormalizedStringElement:
    class Meta:
        name = "normalizedStringElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class PositiveIntegerElement:
    class Meta:
        name = "positiveIntegerElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field()


@dataclass(kw_only=True)
class PositiveIntegerSimpleTypePattern:
    class Meta:
        name = "positiveIntegerSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"\d{3}",
        }
    )


@dataclass(kw_only=True)
class RestrictedLength:
    class Meta:
        name = "restrictedLength"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "length": 2,
        }
    )


@dataclass(kw_only=True)
class RestrictedMaxExclusive:
    class Meta:
        name = "restrictedMaxExclusive"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field(
        metadata={
            "max_exclusive": 3,
        }
    )


@dataclass(kw_only=True)
class RestrictedMaxInclusive:
    class Meta:
        name = "restrictedMaxInclusive"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field(
        metadata={
            "max_inclusive": 3,
        }
    )


@dataclass(kw_only=True)
class RestrictedMaxLength:
    class Meta:
        name = "restrictedMaxLength"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "max_length": 12,
        }
    )


@dataclass(kw_only=True)
class RestrictedMinExclusive:
    class Meta:
        name = "restrictedMinExclusive"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field(
        metadata={
            "min_exclusive": 1,
        }
    )


@dataclass(kw_only=True)
class RestrictedMinInclusive:
    class Meta:
        name = "restrictedMinInclusive"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field(
        metadata={
            "min_inclusive": 1,
        }
    )


@dataclass(kw_only=True)
class RestrictedMinLength:
    class Meta:
        name = "restrictedMinLength"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "min_length": 2,
        }
    )


@dataclass(kw_only=True)
class RestrictedStringMaxLength:
    class Meta:
        name = "restrictedStringMaxLength"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "max_length": 12,
        }
    )


@dataclass(kw_only=True)
class RestrictedStringMinLength:
    class Meta:
        name = "restrictedStringMinLength"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "min_length": 1,
        }
    )


@dataclass(kw_only=True)
class RestrictedStringMinMaxLength:
    class Meta:
        name = "restrictedStringMinMaxLength"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "min_length": 12,
            "max_length": 15,
        }
    )


@dataclass(kw_only=True)
class ShortElement:
    class Meta:
        name = "shortElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field()


@dataclass(kw_only=True)
class ShortSimpleTypePattern:
    class Meta:
        name = "shortSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"\d{3}",
        }
    )


@dataclass(kw_only=True)
class SimpleTypeRenamed:
    class Meta:
        name = "simpleTypeRenamed"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class StringElement:
    class Meta:
        name = "stringElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class StringElementDefaultNamespace:
    class Meta:
        name = "stringElementDefaultNamespace"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class StringSimpleTypePattern:
    class Meta:
        name = "stringSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"\d{3}",
        }
    )


@dataclass(kw_only=True)
class SubstitutionGroup:
    class Meta:
        name = "substitutionGroup"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class TimeElement:
    class Meta:
        name = "timeElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: XmlTime = field()


@dataclass(kw_only=True)
class Title:
    class Meta:
        name = "title"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class TokenElement:
    class Meta:
        name = "tokenElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field()


@dataclass(kw_only=True)
class TokenSimpleTypePattern:
    class Meta:
        name = "tokenSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"1|2",
        }
    )


@dataclass(kw_only=True)
class UnionDateString:
    class Meta:
        name = "unionDateString"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: XmlDate | str = field()


@dataclass(kw_only=True)
class UnionMemberTypes:
    class Meta:
        name = "unionMemberTypes"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int | str = field()


@dataclass(kw_only=True)
class UnionSimpleAndMemberTypes:
    class Meta:
        name = "unionSimpleAndMemberTypes"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: XmlDate | str = field()


@dataclass(kw_only=True)
class UnionSimpleDateString:
    class Meta:
        name = "unionSimpleDateString"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: XmlDate | str = field()


@dataclass(kw_only=True)
class UnsignedByteElement:
    class Meta:
        name = "unsignedByteElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field()


@dataclass(kw_only=True)
class UnsignedIntElement:
    class Meta:
        name = "unsignedIntElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field()


@dataclass(kw_only=True)
class UnsignedIntSimpleTypePattern:
    class Meta:
        name = "unsignedIntSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"\d{3}",
        }
    )


@dataclass(kw_only=True)
class UnsignedLongElement:
    class Meta:
        name = "unsignedLongElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field()


@dataclass(kw_only=True)
class UnsignedLongSimpleTypePattern:
    class Meta:
        name = "unsignedLongSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"\d{3}",
        }
    )


@dataclass(kw_only=True)
class UnsignedShortElement:
    class Meta:
        name = "unsignedShortElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: int = field()


@dataclass(kw_only=True)
class UnsignedShortSimpleTypePattern:
    class Meta:
        name = "unsignedShortSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: str = field(
        metadata={
            "pattern": r"\d{3}",
        }
    )


@dataclass(kw_only=True)
class Assembly1:
    class Meta:
        name = "Assembly"

    part: list[Part1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ComplexTypeAttributeExtension1(ComplexTypeAttributeBase):
    class Meta:
        name = "ComplexTypeAttributeExtension"

    gender: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ComplexTypeSequenceExtension1(ComplexTypeSequenceBase):
    class Meta:
        name = "ComplexTypeSequenceExtension"

    description: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class CustomerName1:
    class Meta:
        name = "CustomerName"

    first_name: FirstName = field(
        metadata={
            "name": "firstName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_name: LastName = field(
        metadata={
            "name": "lastName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class ElementTypeReference1:
    class Meta:
        name = "ElementTypeReference"

    text: ElementTypeReferenced = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class ExtendedSequenceLaxAny1:
    class Meta:
        name = "ExtendedSequenceLaxAny"

    first_element: str = field(
        metadata={
            "name": "firstElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_element: str = field(
        metadata={
            "name": "lastElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    extension: ExtendedSequenceLaxAnyExtension | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ExtendedSequenceLaxOther1:
    class Meta:
        name = "ExtendedSequenceLaxOther"

    first_element: str = field(
        metadata={
            "name": "firstElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_element: str = field(
        metadata={
            "name": "lastElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    extension: ExtendedSequenceLaxOtherExtension | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ExtendedSequenceLax1:
    class Meta:
        name = "ExtendedSequenceLax"

    first_name: str = field(
        metadata={
            "name": "firstName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_name: str = field(
        metadata={
            "name": "lastName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    extension: LaxExtension | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ExtendedSequenceSkipAny1:
    class Meta:
        name = "ExtendedSequenceSkipAny"

    first_element: str = field(
        metadata={
            "name": "firstElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_element: str = field(
        metadata={
            "name": "lastElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    extension: ExtendedSequenceSkipAnyExtension | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ExtendedSequenceSkipOther1:
    class Meta:
        name = "ExtendedSequenceSkipOther"

    first_element: str = field(
        metadata={
            "name": "firstElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_element: str = field(
        metadata={
            "name": "lastElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    extension: ExtendedSequenceSkipOtherExtension | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ExtendedSequenceSkip1:
    class Meta:
        name = "ExtendedSequenceSkip"

    first_name: str = field(
        metadata={
            "name": "firstName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_name: str = field(
        metadata={
            "name": "lastName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    extension: SkipExtension | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ExtendedSequenceStrictAny1:
    class Meta:
        name = "ExtendedSequenceStrictAny"

    first_element: str = field(
        metadata={
            "name": "firstElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_element: str = field(
        metadata={
            "name": "lastElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    extension: ExtendedSequenceStrictAnyExtension | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ExtendedSequenceStrictOther1:
    class Meta:
        name = "ExtendedSequenceStrictOther"

    first_element: str = field(
        metadata={
            "name": "firstElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_element: str = field(
        metadata={
            "name": "lastElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    extension: ExtendedSequenceStrictOtherExtension | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class ExtendedSequenceStrict1:
    class Meta:
        name = "ExtendedSequenceStrict"

    first_name: str = field(
        metadata={
            "name": "firstName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    last_name: str = field(
        metadata={
            "name": "lastName",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    extension: StrictExtension | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class GlobalComplexTypeAbstract1(GlobalComplexTypeExtra):
    class Meta:
        name = "GlobalComplexTypeAbstract"


@dataclass(kw_only=True)
class LocalAttributeSimpleType1:
    class Meta:
        name = "LocalAttributeSimpleType"

    local_element1: str = field(
        metadata={
            "name": "localElement1",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    local_element2: str = field(
        metadata={
            "name": "localElement2",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    local_attribute: LocalAttributeSimpleTypeLocalAttribute | None = field(
        default=None,
        metadata={
            "name": "localAttribute",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class LocalElementSimpleType1:
    class Meta:
        name = "LocalElementSimpleType"

    local_element: LocalElementSimpleTypeLocalElement = field(
        metadata={
            "name": "localElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class Mortgage1:
    class Meta:
        name = "Mortgage"

    amount: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    repayment: Repayment | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )
    interestonly: InterestOnly | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class NestedSequenceElementList1:
    class Meta:
        name = "NestedSequenceElementList"

    nested_item: list[NestedItem] = field(
        default_factory=list,
        metadata={
            "name": "nestedItem",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class Part2(Part1):
    description: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )


@dataclass(kw_only=True)
class AgeList(AgeList1):
    class Meta:
        name = "ageList"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AgeListSequence(AgeListSequence1):
    class Meta:
        name = "ageListSequence"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AllElement(AllElement1):
    class Meta:
        name = "allElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AnyAttributeLax(AnyAttributeLax1):
    class Meta:
        name = "anyAttributeLax"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AnyAttributeOtherLax(AnyAttributeOtherLax1):
    class Meta:
        name = "anyAttributeOtherLax"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AnyAttributeOtherSkip(AnyAttributeOtherSkip1):
    class Meta:
        name = "anyAttributeOtherSkip"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AnyAttributeOtherStrict(AnyAttributeOtherStrict1):
    class Meta:
        name = "anyAttributeOtherStrict"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AnyAttributeSkip(AnyAttributeSkip1):
    class Meta:
        name = "anyAttributeSkip"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AnyAttributeStrict(AnyAttributeStrict1):
    class Meta:
        name = "anyAttributeStrict"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AnySimpleTypeAttribute(AnySimpleTypeAttribute1):
    class Meta:
        name = "anySimpleTypeAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AnyUriattribute(AnyUriattribute1):
    class Meta:
        name = "anyURIAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ArticleColors(ArticleColors1):
    class Meta:
        name = "articleColors"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AttributeDefault(AttributeDefault1):
    class Meta:
        name = "attributeDefault"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AttributeFixed(AttributeFixed1):
    class Meta:
        name = "attributeFixed"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AttributeFormQualified(AttributeFormQualified1):
    class Meta:
        name = "attributeFormQualified"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AttributeFormUnqualified(AttributeFormUnqualified1):
    class Meta:
        name = "attributeFormUnqualified"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AttributeGroup(AttributeGroup1):
    class Meta:
        name = "attributeGroup"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AttributeOptional(AttributeOptional1):
    class Meta:
        name = "attributeOptional"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AttributeRequired(AttributeRequired1):
    class Meta:
        name = "attributeRequired"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class AttributeTypeReference(AttributeTypeReference1):
    class Meta:
        name = "attributeTypeReference"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class BareVector(BareVector1):
    class Meta:
        name = "bareVector"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class Base64BinaryAttribute(Base64BinaryAttribute1):
    class Meta:
        name = "base64BinaryAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class Beatle:
    class Meta:
        name = "beatle"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: Beatle1 = field()


@dataclass(kw_only=True)
class BookPublications(BookPublications1):
    class Meta:
        name = "bookPublications"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class BooleanAttribute(BooleanAttribute1):
    class Meta:
        name = "booleanAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ByteAttribute(ByteAttribute1):
    class Meta:
        name = "byteAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ChoiceChoice(ChoiceChoice1):
    class Meta:
        name = "choiceChoice"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ChoiceElement(ChoiceElement1):
    class Meta:
        name = "choiceElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ChoiceMaxOccursFinite(ChoiceMaxOccursFinite1):
    class Meta:
        name = "choiceMaxOccursFinite"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ChoiceMaxOccursUnbounded(ChoiceMaxOccursUnbounded1):
    class Meta:
        name = "choiceMaxOccursUnbounded"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ChoiceMinOccurs0(ChoiceMinOccurs01):
    class Meta:
        name = "choiceMinOccurs0"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ChoiceMinOccursFinite(ChoiceMinOccursFinite1):
    class Meta:
        name = "choiceMinOccursFinite"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ChoiceSequence(ChoiceSequenceType):
    class Meta:
        name = "choiceSequence"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ClientDetails(ClientDetails1):
    class Meta:
        name = "clientDetails"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ClientName(ClientName1):
    class Meta:
        name = "clientName"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ColorList(ColorList1):
    class Meta:
        name = "colorList"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ComplexTypeAll(ComplexTypeAll1):
    class Meta:
        name = "complexTypeAll"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ComplexTypeAnyAttribute(ComplexTypeAnyAttribute1):
    class Meta:
        name = "complexTypeAnyAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ComplexTypeAttribute(ComplexTypeAttribute1):
    class Meta:
        name = "complexTypeAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ComplexTypeConcrete(ComplexTypeConcrete1):
    class Meta:
        name = "complexTypeConcrete"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ComplexTypeOnlyAttributeGroup(ComplexTypeOnlyAttributeGroup1):
    class Meta:
        name = "complexTypeOnlyAttributeGroup"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ComplexTypeOnlyAttributes(ComplexTypeOnlyAttributes1):
    class Meta:
        name = "complexTypeOnlyAttributes"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ComplexTypeSequence(ComplexTypeSequence1):
    class Meta:
        name = "complexTypeSequence"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class DateAttribute(DateAttribute1):
    class Meta:
        name = "dateAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class DateTimeAttribute(DateTimeAttribute1):
    class Meta:
        name = "dateTimeAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class DecimalAttribute(DecimalAttribute1):
    class Meta:
        name = "decimalAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class DecimalEnumerationType:
    class Meta:
        name = "decimalEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: DecimalEnumerationType1 = field()


@dataclass(kw_only=True)
class DoubleAttribute(DoubleAttribute1):
    class Meta:
        name = "doubleAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class DoubleEnumerationType:
    class Meta:
        name = "doubleEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: DoubleEnumerationType1 = field()


@dataclass(kw_only=True)
class DurationAttribute(DurationAttribute1):
    class Meta:
        name = "durationAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class DurationList(DurationList1):
    class Meta:
        name = "durationList"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class DurationListSequence(DurationListSequence1):
    class Meta:
        name = "durationListSequence"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class EchoAnySimpleTypeElement:
    class Meta:
        name = "echoAnySimpleTypeElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_simple_type_element: AnySimpleTypeElement = field(
        metadata={
            "name": "anySimpleTypeElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAnyTypeElement:
    class Meta:
        name = "echoAnyTypeElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_type_element: AnyTypeElement = field(
        metadata={
            "name": "anyTypeElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAnyUrielement:
    class Meta:
        name = "echoAnyURIElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_urielement: AnyUrielement = field(
        metadata={
            "name": "anyURIElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAppinfoElement:
    class Meta:
        name = "echoAppinfoElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    appinfo_element: AppinfoElement = field(
        metadata={
            "name": "appinfoElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoBase64BinaryElement:
    class Meta:
        name = "echoBase64BinaryElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    base64_binary_element: Base64BinaryElement = field(
        metadata={
            "name": "base64BinaryElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoBooleanElement:
    class Meta:
        name = "echoBooleanElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    boolean_element: BooleanElement = field(
        metadata={
            "name": "booleanElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoByteElement:
    class Meta:
        name = "echoByteElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    byte_element: ByteElement = field(
        metadata={
            "name": "byteElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoByteSimpleTypePattern:
    class Meta:
        name = "echoByteSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    byte_simple_type_pattern: ByteSimpleTypePattern = field(
        metadata={
            "name": "byteSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDateElement:
    class Meta:
        name = "echoDateElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    date_element: DateElement = field(
        metadata={
            "name": "dateElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDateSimpleTypePattern:
    class Meta:
        name = "echoDateSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    date_simple_type_pattern: DateSimpleTypePattern = field(
        metadata={
            "name": "dateSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDateTimeElement:
    class Meta:
        name = "echoDateTimeElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    date_time_element: DateTimeElement = field(
        metadata={
            "name": "dateTimeElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDecimalElement:
    class Meta:
        name = "echoDecimalElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    decimal_element: DecimalElement = field(
        metadata={
            "name": "decimalElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDecimalSimpleTypeFractionDigits:
    class Meta:
        name = "echoDecimalSimpleTypeFractionDigits"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    decimal_simple_type_fraction_digits: DecimalSimpleTypeFractionDigits = (
        field(
            metadata={
                "name": "decimalSimpleTypeFractionDigits",
                "type": "Element",
            }
        )
    )


@dataclass(kw_only=True)
class EchoDecimalSimpleTypePattern:
    class Meta:
        name = "echoDecimalSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    decimal_simple_type_pattern: DecimalSimpleTypePattern = field(
        metadata={
            "name": "decimalSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDecimalSimpleTypeTotalDigits:
    class Meta:
        name = "echoDecimalSimpleTypeTotalDigits"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    decimal_simple_type_total_digits: DecimalSimpleTypeTotalDigits = field(
        metadata={
            "name": "decimalSimpleTypeTotalDigits",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDocumentationElement:
    class Meta:
        name = "echoDocumentationElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    documentation_element: DocumentationElement = field(
        metadata={
            "name": "documentationElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDoubleElement:
    class Meta:
        name = "echoDoubleElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    double_element: DoubleElement = field(
        metadata={
            "name": "doubleElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDoubleSimpleTypePattern:
    class Meta:
        name = "echoDoubleSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    double_simple_type_pattern: DoubleSimpleTypePattern = field(
        metadata={
            "name": "doubleSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDurationElement:
    class Meta:
        name = "echoDurationElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    duration_element: DurationElement = field(
        metadata={
            "name": "durationElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoEntitiesattribute:
    class Meta:
        name = "echoENTITIESAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    entitiesattribute: Entitiesattribute = field(
        metadata={
            "name": "ENTITIESAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoEntitieselement:
    class Meta:
        name = "echoENTITIESElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    entitieselement: Entitieselement = field(
        metadata={
            "name": "ENTITIESElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoEntityattribute:
    class Meta:
        name = "echoENTITYAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    entityattribute: Entityattribute = field(
        metadata={
            "name": "ENTITYAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoEntityelement:
    class Meta:
        name = "echoENTITYElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    entityelement: Entityelement = field(
        metadata={
            "name": "ENTITYElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementEmptyComplexType:
    class Meta:
        name = "echoElementEmptyComplexType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    element_empty_complex_type: ElementEmptyComplexType = field(
        metadata={
            "name": "elementEmptyComplexType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementEmptySequence:
    class Meta:
        name = "echoElementEmptySequence"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    element_empty_sequence: ElementEmptySequence = field(
        metadata={
            "name": "elementEmptySequence",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementFixed:
    class Meta:
        name = "echoElementFixed"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    element_fixed: ElementFixed = field(
        metadata={
            "name": "elementFixed",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementTypeDefaultNamespace:
    class Meta:
        name = "echoElementTypeDefaultNamespace"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    string_element_default_namespace: StringElementDefaultNamespace = field(
        metadata={
            "name": "stringElementDefaultNamespace",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoFloatElement:
    class Meta:
        name = "echoFloatElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    float_element: FloatElement = field(
        metadata={
            "name": "floatElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoFloatSimpleTypePattern:
    class Meta:
        name = "echoFloatSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    float_simple_type_pattern: FloatSimpleTypePattern = field(
        metadata={
            "name": "floatSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGdayElement:
    class Meta:
        name = "echoGDayElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    g_day_element: GDayElement = field(
        metadata={
            "name": "gDayElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGdaySimpleTypePattern:
    class Meta:
        name = "echoGDaySimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    g_day_simple_type_pattern: GDaySimpleTypePattern = field(
        metadata={
            "name": "gDaySimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGmonthDayElement:
    class Meta:
        name = "echoGMonthDayElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    g_month_day_element: GMonthDayElement = field(
        metadata={
            "name": "gMonthDayElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGmonthDaySimpleTypePattern:
    class Meta:
        name = "echoGMonthDaySimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    g_month_day_simple_type_pattern: GMonthDaySimpleTypePattern = field(
        metadata={
            "name": "gMonthDaySimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGmonthElement:
    class Meta:
        name = "echoGMonthElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    g_month_element: GMonthElement = field(
        metadata={
            "name": "gMonthElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGmonthSimpleTypePattern:
    class Meta:
        name = "echoGMonthSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    g_month_simple_type_pattern: GMonthSimpleTypePattern = field(
        metadata={
            "name": "gMonthSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGyearElement:
    class Meta:
        name = "echoGYearElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    g_year_element: GYearElement = field(
        metadata={
            "name": "gYearElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGyearMonthElement:
    class Meta:
        name = "echoGYearMonthElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    g_year_month_element: GYearMonthElement = field(
        metadata={
            "name": "gYearMonthElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGyearMonthSimpleTypePattern:
    class Meta:
        name = "echoGYearMonthSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    g_year_month_simple_type_pattern: GYearMonthSimpleTypePattern = field(
        metadata={
            "name": "gYearMonthSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGyearSimpleTypePattern:
    class Meta:
        name = "echoGYearSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    g_year_simple_type_pattern: GYearSimpleTypePattern = field(
        metadata={
            "name": "gYearSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalElement:
    class Meta:
        name = "echoGlobalElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_element: GlobalElement = field(
        metadata={
            "name": "globalElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalElementAll:
    class Meta:
        name = "echoGlobalElementAll"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_element_all: GlobalElementAll = field(
        metadata={
            "name": "globalElementAll",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalElementBlock:
    class Meta:
        name = "echoGlobalElementBlock"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_element_block: GlobalElementBlock = field(
        metadata={
            "name": "globalElementBlock",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalElementChoice:
    class Meta:
        name = "echoGlobalElementChoice"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_element_choice: GlobalElementChoice = field(
        metadata={
            "name": "globalElementChoice",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalElementComplexTypeEmptyExtension:
    class Meta:
        name = "echoGlobalElementComplexTypeEmptyExtension"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_element_complex_type_empty_extension: GlobalElementComplexTypeEmptyExtension = field(
        metadata={
            "name": "globalElementComplexTypeEmptyExtension",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalElementComplexTypeSequenceExtension:
    class Meta:
        name = "echoGlobalElementComplexTypeSequenceExtension"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_element_complex_type_sequence_extension: GlobalElementComplexTypeSequenceExtension = field(
        metadata={
            "name": "globalElementComplexTypeSequenceExtension",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalElementConcrete:
    class Meta:
        name = "echoGlobalElementConcrete"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_element_concrete: GlobalElementConcrete = field(
        metadata={
            "name": "globalElementConcrete",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalElementDefault:
    class Meta:
        name = "echoGlobalElementDefault"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_element_default: GlobalElementDefault = field(
        metadata={
            "name": "globalElementDefault",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalElementFinal:
    class Meta:
        name = "echoGlobalElementFinal"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_element_final: GlobalElementFinal = field(
        metadata={
            "name": "globalElementFinal",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalElementSequence:
    class Meta:
        name = "echoGlobalElementSequence"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_element_sequence: GlobalElementSequence = field(
        metadata={
            "name": "globalElementSequence",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalElementSequenceAny:
    class Meta:
        name = "echoGlobalElementSequenceAny"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_element_sequence_any: GlobalElementSequenceAny = field(
        metadata={
            "name": "globalElementSequenceAny",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoHexBinaryElement:
    class Meta:
        name = "echoHexBinaryElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    hex_binary_element: HexBinaryElement = field(
        metadata={
            "name": "hexBinaryElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoIdattribute:
    class Meta:
        name = "echoIDAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    idattribute: Idattribute = field(
        metadata={
            "name": "IDAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoIdelement:
    class Meta:
        name = "echoIDElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    idelement: Idelement = field(
        metadata={
            "name": "IDElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoIdrefattribute:
    class Meta:
        name = "echoIDREFAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    idrefattribute: Idrefattribute = field(
        metadata={
            "name": "IDREFAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoIdrefelement:
    class Meta:
        name = "echoIDREFElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    idrefelement: Idrefelement = field(
        metadata={
            "name": "IDREFElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoIdrefsattribute:
    class Meta:
        name = "echoIDREFSAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    idrefsattribute: Idrefsattribute = field(
        metadata={
            "name": "IDREFSAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoIdrefselement:
    class Meta:
        name = "echoIDREFSElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    idrefselement: Idrefselement = field(
        metadata={
            "name": "IDREFSElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoIdentifierName:
    class Meta:
        name = "echoIdentifierName"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    identifier_name: IdentifierName = field(
        metadata={
            "name": "identifierName",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoIntElement:
    class Meta:
        name = "echoIntElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    int_element: IntElement = field(
        metadata={
            "name": "intElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoIntSimpleTypePattern:
    class Meta:
        name = "echoIntSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    int_simple_type_pattern: IntSimpleTypePattern = field(
        metadata={
            "name": "intSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoIntegerElement:
    class Meta:
        name = "echoIntegerElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    integer_element: IntegerElement = field(
        metadata={
            "name": "integerElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoIntegerSimpleTypePattern:
    class Meta:
        name = "echoIntegerSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    integer_simple_type_pattern: IntegerSimpleTypePattern = field(
        metadata={
            "name": "integerSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoLanguageElement:
    class Meta:
        name = "echoLanguageElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    language_element: LanguageElement = field(
        metadata={
            "name": "languageElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoList:
    class Meta:
        name = "echoList"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    list_value: List = field(
        metadata={
            "name": "list",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoLongElement:
    class Meta:
        name = "echoLongElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    long_element: LongElement = field(
        metadata={
            "name": "longElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoLongSimpleTypePattern:
    class Meta:
        name = "echoLongSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    long_simple_type_pattern: LongSimpleTypePattern = field(
        metadata={
            "name": "longSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNcnameAttribute:
    class Meta:
        name = "echoNCNameAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    ncname_attribute: NcnameAttribute = field(
        metadata={
            "name": "NCNameAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNcnameElement:
    class Meta:
        name = "echoNCNameElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    ncname_element: NcnameElement = field(
        metadata={
            "name": "NCNameElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNmtokenattribute:
    class Meta:
        name = "echoNMTOKENAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    nmtokenattribute: Nmtokenattribute = field(
        metadata={
            "name": "NMTOKENAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNmtokenelement:
    class Meta:
        name = "echoNMTOKENElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    nmtokenelement: Nmtokenelement = field(
        metadata={
            "name": "NMTOKENElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNmtokensattribute:
    class Meta:
        name = "echoNMTOKENSAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    nmtokensattribute: Nmtokensattribute = field(
        metadata={
            "name": "NMTOKENSAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNmtokenselement:
    class Meta:
        name = "echoNMTOKENSElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    nmtokenselement: Nmtokenselement = field(
        metadata={
            "name": "NMTOKENSElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNameElement:
    class Meta:
        name = "echoNameElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    name_element: NameElement = field(
        metadata={
            "name": "NameElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNegativeIntegerElement:
    class Meta:
        name = "echoNegativeIntegerElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    negative_integer_element: NegativeIntegerElement = field(
        metadata={
            "name": "negativeIntegerElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNonIdentifierName:
    class Meta:
        name = "echoNonIdentifierName"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    non_identifier_name: NonIdentifierName = field(
        metadata={
            "name": "non-Identifier-Name",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNonNegativeIntegerElement:
    class Meta:
        name = "echoNonNegativeIntegerElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    non_negative_integer_element: NonNegativeIntegerElement = field(
        metadata={
            "name": "nonNegativeIntegerElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNonNegativeIntegerSimpleTypePattern:
    class Meta:
        name = "echoNonNegativeIntegerSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    non_negative_integer_simple_type_pattern: NonNegativeIntegerSimpleTypePattern = field(
        metadata={
            "name": "nonNegativeIntegerSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNonPositiveIntegerElement:
    class Meta:
        name = "echoNonPositiveIntegerElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    non_positive_integer_element: NonPositiveIntegerElement = field(
        metadata={
            "name": "nonPositiveIntegerElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNormalizedStringElement:
    class Meta:
        name = "echoNormalizedStringElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    normalized_string_element: NormalizedStringElement = field(
        metadata={
            "name": "normalizedStringElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoPositiveIntegerElement:
    class Meta:
        name = "echoPositiveIntegerElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    positive_integer_element: PositiveIntegerElement = field(
        metadata={
            "name": "positiveIntegerElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoPositiveIntegerSimpleTypePattern:
    class Meta:
        name = "echoPositiveIntegerSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    positive_integer_simple_type_pattern: PositiveIntegerSimpleTypePattern = (
        field(
            metadata={
                "name": "positiveIntegerSimpleTypePattern",
                "type": "Element",
            }
        )
    )


@dataclass(kw_only=True)
class EchoQnameAttribute:
    class Meta:
        name = "echoQNameAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    qname_attribute: QnameAttribute = field(
        metadata={
            "name": "QNameAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoQnameElement:
    class Meta:
        name = "echoQNameElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    qname_element: QnameElement = field(
        metadata={
            "name": "QNameElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoRestrictedLength:
    class Meta:
        name = "echoRestrictedLength"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    restricted_length: RestrictedLength = field(
        metadata={
            "name": "restrictedLength",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoRestrictedMaxExclusive:
    class Meta:
        name = "echoRestrictedMaxExclusive"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    restricted_max_exclusive: RestrictedMaxExclusive = field(
        metadata={
            "name": "restrictedMaxExclusive",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoRestrictedMaxInclusive:
    class Meta:
        name = "echoRestrictedMaxInclusive"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    restricted_max_inclusive: RestrictedMaxInclusive = field(
        metadata={
            "name": "restrictedMaxInclusive",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoRestrictedMaxLength:
    class Meta:
        name = "echoRestrictedMaxLength"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    restricted_max_length: RestrictedMaxLength = field(
        metadata={
            "name": "restrictedMaxLength",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoRestrictedMinExclusive:
    class Meta:
        name = "echoRestrictedMinExclusive"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    restricted_min_exclusive: RestrictedMinExclusive = field(
        metadata={
            "name": "restrictedMinExclusive",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoRestrictedMinInclusive:
    class Meta:
        name = "echoRestrictedMinInclusive"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    restricted_min_inclusive: RestrictedMinInclusive = field(
        metadata={
            "name": "restrictedMinInclusive",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoRestrictedMinLength:
    class Meta:
        name = "echoRestrictedMinLength"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    restricted_min_length: RestrictedMinLength = field(
        metadata={
            "name": "restrictedMinLength",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoRestrictedStringMaxLength:
    class Meta:
        name = "echoRestrictedStringMaxLength"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    restricted_string_max_length: RestrictedStringMaxLength = field(
        metadata={
            "name": "restrictedStringMaxLength",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoRestrictedStringMinLength:
    class Meta:
        name = "echoRestrictedStringMinLength"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    restricted_string_min_length: RestrictedStringMinLength = field(
        metadata={
            "name": "restrictedStringMinLength",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoRestrictedStringMinMaxLength:
    class Meta:
        name = "echoRestrictedStringMinMaxLength"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    restricted_string_min_max_length: RestrictedStringMinMaxLength = field(
        metadata={
            "name": "restrictedStringMinMaxLength",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoShortElement:
    class Meta:
        name = "echoShortElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    short_element: ShortElement = field(
        metadata={
            "name": "shortElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoShortSimpleTypePattern:
    class Meta:
        name = "echoShortSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    short_simple_type_pattern: ShortSimpleTypePattern = field(
        metadata={
            "name": "shortSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSimpleTypeRenamed:
    class Meta:
        name = "echoSimpleTypeRenamed"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    simple_type_renamed: SimpleTypeRenamed = field(
        metadata={
            "name": "simpleTypeRenamed",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoStringElement:
    class Meta:
        name = "echoStringElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    string_element: StringElement = field(
        metadata={
            "name": "stringElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoStringSimpleTypePattern:
    class Meta:
        name = "echoStringSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    string_simple_type_pattern: StringSimpleTypePattern = field(
        metadata={
            "name": "stringSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoTimeElement:
    class Meta:
        name = "echoTimeElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    time_element: TimeElement = field(
        metadata={
            "name": "timeElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoTokenElement:
    class Meta:
        name = "echoTokenElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    token_element: TokenElement = field(
        metadata={
            "name": "tokenElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoTokenSimpleTypePattern:
    class Meta:
        name = "echoTokenSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    token_simple_type_pattern: TokenSimpleTypePattern = field(
        metadata={
            "name": "tokenSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnionDateString:
    class Meta:
        name = "echoUnionDateString"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    union_date_string: UnionDateString = field(
        metadata={
            "name": "unionDateString",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnionMemberTypes:
    class Meta:
        name = "echoUnionMemberTypes"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    union_member_types: UnionMemberTypes = field(
        metadata={
            "name": "unionMemberTypes",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnionSimpleAndMemberTypes:
    class Meta:
        name = "echoUnionSimpleAndMemberTypes"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    union_simple_and_member_types: UnionSimpleAndMemberTypes = field(
        metadata={
            "name": "unionSimpleAndMemberTypes",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnionSimpleDateString:
    class Meta:
        name = "echoUnionSimpleDateString"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    union_simple_date_string: UnionSimpleDateString = field(
        metadata={
            "name": "unionSimpleDateString",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnsignedByteElement:
    class Meta:
        name = "echoUnsignedByteElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    unsigned_byte_element: UnsignedByteElement = field(
        metadata={
            "name": "unsignedByteElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnsignedIntElement:
    class Meta:
        name = "echoUnsignedIntElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    unsigned_int_element: UnsignedIntElement = field(
        metadata={
            "name": "unsignedIntElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnsignedIntSimpleTypePattern:
    class Meta:
        name = "echoUnsignedIntSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    unsigned_int_simple_type_pattern: UnsignedIntSimpleTypePattern = field(
        metadata={
            "name": "unsignedIntSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnsignedLongElement:
    class Meta:
        name = "echoUnsignedLongElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    unsigned_long_element: UnsignedLongElement = field(
        metadata={
            "name": "unsignedLongElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnsignedLongSimpleTypePattern:
    class Meta:
        name = "echoUnsignedLongSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    unsigned_long_simple_type_pattern: UnsignedLongSimpleTypePattern = field(
        metadata={
            "name": "unsignedLongSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnsignedShortElement:
    class Meta:
        name = "echoUnsignedShortElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    unsigned_short_element: UnsignedShortElement = field(
        metadata={
            "name": "unsignedShortElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnsignedShortSimpleTypePattern:
    class Meta:
        name = "echoUnsignedShortSimpleTypePattern"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    unsigned_short_simple_type_pattern: UnsignedShortSimpleTypePattern = field(
        metadata={
            "name": "unsignedShortSimpleTypePattern",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class ElementDefault(ElementDefault1):
    class Meta:
        name = "elementDefault"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ElementFormQualified(ElementFormQualified1):
    class Meta:
        name = "elementFormQualified"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ElementFormUnqualified(ElementFormUnqualified1):
    class Meta:
        name = "elementFormUnqualified"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ElementGroup(ElementGroup1):
    class Meta:
        name = "elementGroup"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ElementMaxOccurs1(ElementMaxOccurs11):
    class Meta:
        name = "elementMaxOccurs1"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ElementMinOccurs0(ElementMinOccurs01):
    class Meta:
        name = "elementMinOccurs0"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ElementMinOccurs1(ElementMinOccurs11):
    class Meta:
        name = "elementMinOccurs1"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ElementMinOccursFinite(ElementMinOccursFinite1):
    class Meta:
        name = "elementMinOccursFinite"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ExtendedSimpleContent(ExtendedSimpleContent1):
    class Meta:
        name = "extendedSimpleContent"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ExtendedSimpleType(ExtendedSimpleType1):
    class Meta:
        name = "extendedSimpleType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class FloatAttribute(FloatAttribute1):
    class Meta:
        name = "floatAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class FloatEnumerationType:
    class Meta:
        name = "floatEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: FloatEnumerationType1 = field()


@dataclass(kw_only=True)
class Fruit(Fruit1):
    class Meta:
        name = "fruit"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class GDayAttribute(GdayAttribute1):
    class Meta:
        name = "gDayAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class GMonthAttribute(GmonthAttribute1):
    class Meta:
        name = "gMonthAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class GMonthDayAttribute(GmonthDayAttribute1):
    class Meta:
        name = "gMonthDayAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class GYearAttribute(GyearAttribute1):
    class Meta:
        name = "gYearAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class GYearMonthAttribute(GyearMonthAttribute1):
    class Meta:
        name = "gYearMonthAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class GlobalAttribute(GlobalAttribute1):
    class Meta:
        name = "globalAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class GlobalAttributeSimpleTypeComplexType:
    class Meta:
        name = "globalAttributeSimpleTypeComplexType"

    global_attribute_simple_type_element: str = field(
        metadata={
            "name": "globalAttributeSimpleTypeElement",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        }
    )
    global_attribute_simple_type_attr: (
        GlobalAttributeSimpleTypeAttrValue | None
    ) = field(
        default=None,
        metadata={
            "name": "globalAttributeSimpleTypeAttr",
            "type": "Attribute",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class GlobalComplexType(GlobalComplexType1):
    class Meta:
        name = "globalComplexType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class GlobalComplexTypeBlock(BlockAll):
    class Meta:
        name = "globalComplexTypeBlock"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class GlobalComplexTypeEmptyExtension(GlobalComplexTypeEmptyExtension1):
    class Meta:
        name = "globalComplexTypeEmptyExtension"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class GlobalElementAbstractSub(GlobalElementAbstractSubHead):
    class Meta:
        name = "globalElementAbstractSub"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class GlobalElementSimpleType:
    class Meta:
        name = "globalElementSimpleType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: GlobalElementSimpleTypeValue = field()


@dataclass(kw_only=True)
class GlobalSimpleType:
    class Meta:
        name = "globalSimpleType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: GlobalSimpleType1 = field()


@dataclass(kw_only=True)
class HexBinaryAttribute(HexBinaryAttribute1):
    class Meta:
        name = "hexBinaryAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class IdExample(IdExample1):
    class Meta:
        name = "idExample"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class IntAttribute(IntAttribute1):
    class Meta:
        name = "intAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class IntEnumerationType:
    class Meta:
        name = "intEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: IntEnumerationType1 = field()


@dataclass(kw_only=True)
class IntegerAttribute(IntegerAttribute1):
    class Meta:
        name = "integerAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class IntegerEnumerationType:
    class Meta:
        name = "integerEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: IntegerEnumerationType1 = field()


@dataclass(kw_only=True)
class ItemColors(ItemColors1):
    class Meta:
        name = "itemColors"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ItemColors2(ItemColors21):
    class Meta:
        name = "itemColors2"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class LanguageAttribute(LanguageAttribute1):
    class Meta:
        name = "languageAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class LanguageEnumerationType:
    class Meta:
        name = "languageEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: LanguageEnumerationType1 = field()


@dataclass(kw_only=True)
class LocalElementComplexType(LocalElementComplexType1):
    class Meta:
        name = "localElementComplexType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class LongAttribute(LongAttribute1):
    class Meta:
        name = "longAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class LongEnumerationType:
    class Meta:
        name = "longEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: LongEnumerationType1 = field()


@dataclass(kw_only=True)
class MaxOccurs1(MaxOccurs11):
    class Meta:
        name = "maxOccurs1"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class MinOccurs1(MinOccurs11):
    class Meta:
        name = "minOccurs1"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class MixedComplexContent(MixedComplexContent1):
    class Meta:
        name = "mixedComplexContent"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class MixedContentType(MixedContentType1):
    class Meta:
        name = "mixedContentType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class MyAgeDetails(MyAgeDetails1):
    class Meta:
        name = "myAgeDetails"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class NMtokenenumerationType:
    class Meta:
        name = "nMTOKENEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: NmtokenenumerationType1 = field()


@dataclass(kw_only=True)
class NameAttribute(NameAttribute1):
    class Meta:
        name = "nameAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class NegativeIntegerAttribute(NegativeIntegerAttribute1):
    class Meta:
        name = "negativeIntegerAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class NillableMiddleName(NillableMiddleName1):
    class Meta:
        name = "nillableMiddleName"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class NillableOptionalMiddleName(NillableOptionalMiddleName1):
    class Meta:
        name = "nillableOptionalMiddleName"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class NonNegativeIntegerAttribute(NonNegativeIntegerAttribute1):
    class Meta:
        name = "nonNegativeIntegerAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class NonNegativeIntegerEnumerationType:
    class Meta:
        name = "nonNegativeIntegerEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: NonNegativeIntegerEnumerationType1 = field()


@dataclass(kw_only=True)
class NonPositiveIntegerAttribute(NonPositiveIntegerAttribute1):
    class Meta:
        name = "nonPositiveIntegerAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class NormalizedStringAttribute(NormalizedStringAttribute1):
    class Meta:
        name = "normalizedStringAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class NotMixed(NotMixed1):
    class Meta:
        name = "notMixed"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class NotNillableElement(NotNillableElement1):
    class Meta:
        name = "notNillableElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class NullEnumerationType:
    class Meta:
        name = "nullEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: NullEnumerationType1 = field()


@dataclass(kw_only=True)
class Part(Part1):
    class Meta:
        name = "part"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class PositiveIntegerAttribute(PositiveIntegerAttribute1):
    class Meta:
        name = "positiveIntegerAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class PositiveIntegerEnumerationType:
    class Meta:
        name = "positiveIntegerEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: PositiveIntegerEnumerationType1 = field()


@dataclass(kw_only=True)
class PrecisionDecimal:
    class Meta:
        name = "precisionDecimal"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: Decimal | float | PrecisionDecimalValue = field(
        metadata={
            "total_digits": 16,
        }
    )


@dataclass(kw_only=True)
class Publications(Publications1):
    class Meta:
        name = "publications"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class SequenceAnyStrict(SequenceAnyStrict1):
    class Meta:
        name = "sequenceAnyStrict"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class SequenceChoice(SequenceChoiceType):
    class Meta:
        name = "sequenceChoice"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class SequenceElement(SequenceElement1):
    class Meta:
        name = "sequenceElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class SequenceMinOccurs0(SequenceMinOccurs01):
    class Meta:
        name = "sequenceMinOccurs0"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class SequenceMinOccurs1(SequenceMinOccurs11):
    class Meta:
        name = "sequenceMinOccurs1"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class SequenceSequenceElement(SequenceSequenceElement1):
    class Meta:
        name = "sequenceSequenceElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class SequenceSingleRepeatedElement(SequenceSingleRepeatedElement1):
    class Meta:
        name = "sequenceSingleRepeatedElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ShortAttribute(ShortAttribute1):
    class Meta:
        name = "shortAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ShortEnumerationType:
    class Meta:
        name = "shortEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: ShortEnumerationType1 = field()


@dataclass(kw_only=True)
class SimpleContentAnyAttribute(SimpleContentAnyAttribute1):
    class Meta:
        name = "simpleContentAnyAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class SimpleTypeAttributes(SimpleTypeAttributes1):
    class Meta:
        name = "simpleTypeAttributes"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class SimpleTypeEnumerationType:
    class Meta:
        name = "simpleTypeEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: SimpleTypeEnumerationType1 = field()


@dataclass(kw_only=True)
class StringAttribute(StringAttribute1):
    class Meta:
        name = "stringAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class SubstitutionElement(SubstitutionGroup):
    class Meta:
        name = "substitutionElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class Summer(Summer1):
    class Meta:
        name = "summer"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class TimeAttribute(TimeAttribute1):
    class Meta:
        name = "timeAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class TokenAttribute(TokenAttribute1):
    class Meta:
        name = "tokenAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class TokenEnumerationType:
    class Meta:
        name = "tokenEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: TokenEnumerationType1 = field()


@dataclass(kw_only=True)
class Unique(Unique1):
    class Meta:
        name = "unique"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class UnsignedByteAttribute(UnsignedByteAttribute1):
    class Meta:
        name = "unsignedByteAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class UnsignedIntAttribute(UnsignedIntAttribute1):
    class Meta:
        name = "unsignedIntAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class UnsignedIntEnumerationType:
    class Meta:
        name = "unsignedIntEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: UnsignedIntEnumerationType1 = field()


@dataclass(kw_only=True)
class UnsignedLongAttribute(UnsignedLongAttribute1):
    class Meta:
        name = "unsignedLongAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class UnsignedLongEnumerationType:
    class Meta:
        name = "unsignedLongEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: UnsignedLongEnumerationType1 = field()


@dataclass(kw_only=True)
class UnsignedShortAttribute(UnsignedShortAttribute1):
    class Meta:
        name = "unsignedShortAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class UnsignedShortEnumerationType:
    class Meta:
        name = "unsignedShortEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    value: UnsignedShortEnumerationType1 = field()


@dataclass(kw_only=True)
class Winter(Winter1):
    class Meta:
        name = "winter"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class GlobalElementAbstract1:
    class Meta:
        name = "GlobalElementAbstract"

    global_element_abstract_sub: GlobalElementAbstractSub | None = field(
        default=None,
        metadata={
            "name": "globalElementAbstractSub",
            "type": "Element",
            "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
        },
    )


@dataclass(kw_only=True)
class PortTypeEchoAnySimpleTypeElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnySimpleTypeElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_simple_type_element: EchoAnySimpleTypeElement = field(
            metadata={
                "name": "echoAnySimpleTypeElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAnySimpleTypeElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnySimpleTypeElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_simple_type_element: EchoAnySimpleTypeElement | None = field(
            default=None,
            metadata={
                "name": "echoAnySimpleTypeElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAnySimpleTypeElementOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAnyTypeElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyTypeElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_type_element: EchoAnyTypeElement = field(
            metadata={
                "name": "echoAnyTypeElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAnyTypeElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyTypeElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_type_element: EchoAnyTypeElement | None = field(
            default=None,
            metadata={
                "name": "echoAnyTypeElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAnyTypeElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAnyUrielementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyUrielementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_urielement: EchoAnyUrielement = field(
            metadata={
                "name": "echoAnyURIElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAnyUrielementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyUrielementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_urielement: EchoAnyUrielement | None = field(
            default=None,
            metadata={
                "name": "echoAnyURIElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAnyUrielementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAppinfoElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAppinfoElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_appinfo_element: EchoAppinfoElement = field(
            metadata={
                "name": "echoAppinfoElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAppinfoElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAppinfoElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_appinfo_element: EchoAppinfoElement | None = field(
            default=None,
            metadata={
                "name": "echoAppinfoElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAppinfoElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoBase64BinaryElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoBase64BinaryElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_base64_binary_element: EchoBase64BinaryElement = field(
            metadata={
                "name": "echoBase64BinaryElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoBase64BinaryElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoBase64BinaryElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_base64_binary_element: EchoBase64BinaryElement | None = field(
            default=None,
            metadata={
                "name": "echoBase64BinaryElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoBase64BinaryElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoBooleanElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoBooleanElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_boolean_element: EchoBooleanElement = field(
            metadata={
                "name": "echoBooleanElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoBooleanElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoBooleanElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_boolean_element: EchoBooleanElement | None = field(
            default=None,
            metadata={
                "name": "echoBooleanElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoBooleanElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoByteElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoByteElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_byte_element: EchoByteElement = field(
            metadata={
                "name": "echoByteElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoByteElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoByteElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_byte_element: EchoByteElement | None = field(
            default=None,
            metadata={
                "name": "echoByteElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoByteElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoByteSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoByteSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_byte_simple_type_pattern: EchoByteSimpleTypePattern = field(
            metadata={
                "name": "echoByteSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoByteSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoByteSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_byte_simple_type_pattern: EchoByteSimpleTypePattern | None = (
            field(
                default=None,
                metadata={
                    "name": "echoByteSimpleTypePattern",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoByteSimpleTypePatternOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoDateElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDateElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_date_element: EchoDateElement = field(
            metadata={
                "name": "echoDateElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDateElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDateElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_date_element: EchoDateElement | None = field(
            default=None,
            metadata={
                "name": "echoDateElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoDateElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoDateSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDateSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_date_simple_type_pattern: EchoDateSimpleTypePattern = field(
            metadata={
                "name": "echoDateSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDateSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDateSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_date_simple_type_pattern: EchoDateSimpleTypePattern | None = (
            field(
                default=None,
                metadata={
                    "name": "echoDateSimpleTypePattern",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoDateSimpleTypePatternOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoDateTimeElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDateTimeElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_date_time_element: EchoDateTimeElement = field(
            metadata={
                "name": "echoDateTimeElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDateTimeElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDateTimeElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_date_time_element: EchoDateTimeElement | None = field(
            default=None,
            metadata={
                "name": "echoDateTimeElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoDateTimeElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoDecimalElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDecimalElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_decimal_element: EchoDecimalElement = field(
            metadata={
                "name": "echoDecimalElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDecimalElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDecimalElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_decimal_element: EchoDecimalElement | None = field(
            default=None,
            metadata={
                "name": "echoDecimalElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoDecimalElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoDecimalSimpleTypeFractionDigitsInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDecimalSimpleTypeFractionDigitsInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_decimal_simple_type_fraction_digits: EchoDecimalSimpleTypeFractionDigits = field(
            metadata={
                "name": "echoDecimalSimpleTypeFractionDigits",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDecimalSimpleTypeFractionDigitsOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDecimalSimpleTypeFractionDigitsOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_decimal_simple_type_fraction_digits: (
            EchoDecimalSimpleTypeFractionDigits | None
        ) = field(
            default=None,
            metadata={
                "name": "echoDecimalSimpleTypeFractionDigits",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoDecimalSimpleTypeFractionDigitsOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoDecimalSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDecimalSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_decimal_simple_type_pattern: EchoDecimalSimpleTypePattern = field(
            metadata={
                "name": "echoDecimalSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDecimalSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDecimalSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_decimal_simple_type_pattern: (
            EchoDecimalSimpleTypePattern | None
        ) = field(
            default=None,
            metadata={
                "name": "echoDecimalSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoDecimalSimpleTypePatternOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoDecimalSimpleTypeTotalDigitsInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDecimalSimpleTypeTotalDigitsInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_decimal_simple_type_total_digits: EchoDecimalSimpleTypeTotalDigits = field(
            metadata={
                "name": "echoDecimalSimpleTypeTotalDigits",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDecimalSimpleTypeTotalDigitsOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDecimalSimpleTypeTotalDigitsOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_decimal_simple_type_total_digits: (
            EchoDecimalSimpleTypeTotalDigits | None
        ) = field(
            default=None,
            metadata={
                "name": "echoDecimalSimpleTypeTotalDigits",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoDecimalSimpleTypeTotalDigitsOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoDocumentationElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDocumentationElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_documentation_element: EchoDocumentationElement = field(
            metadata={
                "name": "echoDocumentationElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDocumentationElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDocumentationElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_documentation_element: EchoDocumentationElement | None = field(
            default=None,
            metadata={
                "name": "echoDocumentationElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoDocumentationElementOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoDoubleElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDoubleElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_double_element: EchoDoubleElement = field(
            metadata={
                "name": "echoDoubleElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDoubleElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDoubleElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_double_element: EchoDoubleElement | None = field(
            default=None,
            metadata={
                "name": "echoDoubleElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoDoubleElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoDoubleSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDoubleSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_double_simple_type_pattern: EchoDoubleSimpleTypePattern = field(
            metadata={
                "name": "echoDoubleSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDoubleSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDoubleSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_double_simple_type_pattern: EchoDoubleSimpleTypePattern | None = (
            field(
                default=None,
                metadata={
                    "name": "echoDoubleSimpleTypePattern",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoDoubleSimpleTypePatternOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoDurationElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDurationElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_duration_element: EchoDurationElement = field(
            metadata={
                "name": "echoDurationElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDurationElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDurationElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_duration_element: EchoDurationElement | None = field(
            default=None,
            metadata={
                "name": "echoDurationElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoDurationElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoEntitiesattributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoEntitiesattributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_entitiesattribute: EchoEntitiesattribute = field(
            metadata={
                "name": "echoENTITIESAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoEntitiesattributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoEntitiesattributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_entitiesattribute: EchoEntitiesattribute | None = field(
            default=None,
            metadata={
                "name": "echoENTITIESAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoEntitiesattributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoEntitieselementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoEntitieselementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_entitieselement: EchoEntitieselement = field(
            metadata={
                "name": "echoENTITIESElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoEntitieselementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoEntitieselementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_entitieselement: EchoEntitieselement | None = field(
            default=None,
            metadata={
                "name": "echoENTITIESElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoEntitieselementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoEntityattributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoEntityattributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_entityattribute: EchoEntityattribute = field(
            metadata={
                "name": "echoENTITYAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoEntityattributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoEntityattributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_entityattribute: EchoEntityattribute | None = field(
            default=None,
            metadata={
                "name": "echoENTITYAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoEntityattributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoEntityelementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoEntityelementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_entityelement: EchoEntityelement = field(
            metadata={
                "name": "echoENTITYElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoEntityelementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoEntityelementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_entityelement: EchoEntityelement | None = field(
            default=None,
            metadata={
                "name": "echoENTITYElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoEntityelementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementEmptyComplexTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementEmptyComplexTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_empty_complex_type: EchoElementEmptyComplexType = field(
            metadata={
                "name": "echoElementEmptyComplexType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementEmptyComplexTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementEmptyComplexTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_empty_complex_type: EchoElementEmptyComplexType | None = (
            field(
                default=None,
                metadata={
                    "name": "echoElementEmptyComplexType",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoElementEmptyComplexTypeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementEmptySequenceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementEmptySequenceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_empty_sequence: EchoElementEmptySequence = field(
            metadata={
                "name": "echoElementEmptySequence",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementEmptySequenceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementEmptySequenceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_empty_sequence: EchoElementEmptySequence | None = field(
            default=None,
            metadata={
                "name": "echoElementEmptySequence",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoElementEmptySequenceOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementFixedInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementFixedInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_fixed: EchoElementFixed = field(
            metadata={
                "name": "echoElementFixed",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementFixedOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementFixedOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_fixed: EchoElementFixed | None = field(
            default=None,
            metadata={
                "name": "echoElementFixed",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoElementFixedOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementTypeDefaultNamespaceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementTypeDefaultNamespaceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_type_default_namespace: EchoElementTypeDefaultNamespace = field(
            metadata={
                "name": "echoElementTypeDefaultNamespace",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementTypeDefaultNamespaceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementTypeDefaultNamespaceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_type_default_namespace: (
            EchoElementTypeDefaultNamespace | None
        ) = field(
            default=None,
            metadata={
                "name": "echoElementTypeDefaultNamespace",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoElementTypeDefaultNamespaceOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoFloatElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoFloatElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_float_element: EchoFloatElement = field(
            metadata={
                "name": "echoFloatElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoFloatElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoFloatElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_float_element: EchoFloatElement | None = field(
            default=None,
            metadata={
                "name": "echoFloatElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoFloatElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoFloatSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoFloatSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_float_simple_type_pattern: EchoFloatSimpleTypePattern = field(
            metadata={
                "name": "echoFloatSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoFloatSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoFloatSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_float_simple_type_pattern: EchoFloatSimpleTypePattern | None = (
            field(
                default=None,
                metadata={
                    "name": "echoFloatSimpleTypePattern",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoFloatSimpleTypePatternOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGdayElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGdayElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gday_element: EchoGdayElement = field(
            metadata={
                "name": "echoGDayElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGdayElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGdayElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gday_element: EchoGdayElement | None = field(
            default=None,
            metadata={
                "name": "echoGDayElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGdayElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGdaySimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGdaySimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gday_simple_type_pattern: EchoGdaySimpleTypePattern = field(
            metadata={
                "name": "echoGDaySimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGdaySimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGdaySimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gday_simple_type_pattern: EchoGdaySimpleTypePattern | None = (
            field(
                default=None,
                metadata={
                    "name": "echoGDaySimpleTypePattern",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoGdaySimpleTypePatternOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGmonthDayElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGmonthDayElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gmonth_day_element: EchoGmonthDayElement = field(
            metadata={
                "name": "echoGMonthDayElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGmonthDayElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGmonthDayElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gmonth_day_element: EchoGmonthDayElement | None = field(
            default=None,
            metadata={
                "name": "echoGMonthDayElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGmonthDayElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGmonthDaySimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGmonthDaySimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gmonth_day_simple_type_pattern: EchoGmonthDaySimpleTypePattern = field(
            metadata={
                "name": "echoGMonthDaySimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGmonthDaySimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGmonthDaySimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gmonth_day_simple_type_pattern: (
            EchoGmonthDaySimpleTypePattern | None
        ) = field(
            default=None,
            metadata={
                "name": "echoGMonthDaySimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoGmonthDaySimpleTypePatternOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGmonthElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGmonthElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gmonth_element: EchoGmonthElement = field(
            metadata={
                "name": "echoGMonthElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGmonthElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGmonthElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gmonth_element: EchoGmonthElement | None = field(
            default=None,
            metadata={
                "name": "echoGMonthElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGmonthElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGmonthSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGmonthSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gmonth_simple_type_pattern: EchoGmonthSimpleTypePattern = field(
            metadata={
                "name": "echoGMonthSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGmonthSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGmonthSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gmonth_simple_type_pattern: EchoGmonthSimpleTypePattern | None = (
            field(
                default=None,
                metadata={
                    "name": "echoGMonthSimpleTypePattern",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoGmonthSimpleTypePatternOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGyearElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGyearElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gyear_element: EchoGyearElement = field(
            metadata={
                "name": "echoGYearElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGyearElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGyearElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gyear_element: EchoGyearElement | None = field(
            default=None,
            metadata={
                "name": "echoGYearElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGyearElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGyearMonthElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGyearMonthElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gyear_month_element: EchoGyearMonthElement = field(
            metadata={
                "name": "echoGYearMonthElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGyearMonthElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGyearMonthElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gyear_month_element: EchoGyearMonthElement | None = field(
            default=None,
            metadata={
                "name": "echoGYearMonthElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGyearMonthElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGyearMonthSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGyearMonthSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gyear_month_simple_type_pattern: EchoGyearMonthSimpleTypePattern = field(
            metadata={
                "name": "echoGYearMonthSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGyearMonthSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGyearMonthSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gyear_month_simple_type_pattern: (
            EchoGyearMonthSimpleTypePattern | None
        ) = field(
            default=None,
            metadata={
                "name": "echoGYearMonthSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoGyearMonthSimpleTypePatternOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGyearSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGyearSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gyear_simple_type_pattern: EchoGyearSimpleTypePattern = field(
            metadata={
                "name": "echoGYearSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGyearSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGyearSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gyear_simple_type_pattern: EchoGyearSimpleTypePattern | None = (
            field(
                default=None,
                metadata={
                    "name": "echoGYearSimpleTypePattern",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoGyearSimpleTypePatternOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementAllInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementAllInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_all: EchoGlobalElementAll = field(
            metadata={
                "name": "echoGlobalElementAll",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementAllOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementAllOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_all: EchoGlobalElementAll | None = field(
            default=None,
            metadata={
                "name": "echoGlobalElementAll",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGlobalElementAllOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementBlockInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementBlockInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_block: EchoGlobalElementBlock = field(
            metadata={
                "name": "echoGlobalElementBlock",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementBlockOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementBlockOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_block: EchoGlobalElementBlock | None = field(
            default=None,
            metadata={
                "name": "echoGlobalElementBlock",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGlobalElementBlockOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementChoiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementChoiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_choice: EchoGlobalElementChoice = field(
            metadata={
                "name": "echoGlobalElementChoice",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementChoiceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementChoiceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_choice: EchoGlobalElementChoice | None = field(
            default=None,
            metadata={
                "name": "echoGlobalElementChoice",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGlobalElementChoiceOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementComplexTypeEmptyExtensionInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementComplexTypeEmptyExtensionInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_complex_type_empty_extension: EchoGlobalElementComplexTypeEmptyExtension = field(
            metadata={
                "name": "echoGlobalElementComplexTypeEmptyExtension",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementComplexTypeEmptyExtensionOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementComplexTypeEmptyExtensionOutput.Body = (
        field(
            metadata={
                "name": "Body",
                "type": "Element",
            }
        )
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_complex_type_empty_extension: (
            EchoGlobalElementComplexTypeEmptyExtension | None
        ) = field(
            default=None,
            metadata={
                "name": "echoGlobalElementComplexTypeEmptyExtension",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoGlobalElementComplexTypeEmptyExtensionOutput.Body.Fault
            | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementComplexTypeSequenceExtensionInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementComplexTypeSequenceExtensionInput.Body = (
        field(
            metadata={
                "name": "Body",
                "type": "Element",
            }
        )
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_complex_type_sequence_extension: EchoGlobalElementComplexTypeSequenceExtension = field(
            metadata={
                "name": "echoGlobalElementComplexTypeSequenceExtension",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementComplexTypeSequenceExtensionOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementComplexTypeSequenceExtensionOutput.Body = (
        field(
            metadata={
                "name": "Body",
                "type": "Element",
            }
        )
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_complex_type_sequence_extension: (
            EchoGlobalElementComplexTypeSequenceExtension | None
        ) = field(
            default=None,
            metadata={
                "name": "echoGlobalElementComplexTypeSequenceExtension",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoGlobalElementComplexTypeSequenceExtensionOutput.Body.Fault
            | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementConcreteInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementConcreteInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_concrete: EchoGlobalElementConcrete = field(
            metadata={
                "name": "echoGlobalElementConcrete",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementConcreteOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementConcreteOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_concrete: EchoGlobalElementConcrete | None = field(
            default=None,
            metadata={
                "name": "echoGlobalElementConcrete",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGlobalElementConcreteOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementDefaultInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementDefaultInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_default: EchoGlobalElementDefault = field(
            metadata={
                "name": "echoGlobalElementDefault",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementDefaultOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementDefaultOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_default: EchoGlobalElementDefault | None = field(
            default=None,
            metadata={
                "name": "echoGlobalElementDefault",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGlobalElementDefaultOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementFinalInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementFinalInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_final: EchoGlobalElementFinal = field(
            metadata={
                "name": "echoGlobalElementFinal",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementFinalOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementFinalOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_final: EchoGlobalElementFinal | None = field(
            default=None,
            metadata={
                "name": "echoGlobalElementFinal",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGlobalElementFinalOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementSequenceAnyInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementSequenceAnyInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_sequence_any: EchoGlobalElementSequenceAny = field(
            metadata={
                "name": "echoGlobalElementSequenceAny",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementSequenceAnyOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementSequenceAnyOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_sequence_any: (
            EchoGlobalElementSequenceAny | None
        ) = field(
            default=None,
            metadata={
                "name": "echoGlobalElementSequenceAny",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGlobalElementSequenceAnyOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementSequenceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementSequenceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_sequence: EchoGlobalElementSequence = field(
            metadata={
                "name": "echoGlobalElementSequence",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementSequenceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementSequenceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_sequence: EchoGlobalElementSequence | None = field(
            default=None,
            metadata={
                "name": "echoGlobalElementSequence",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGlobalElementSequenceOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element: EchoGlobalElement = field(
            metadata={
                "name": "echoGlobalElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element: EchoGlobalElement | None = field(
            default=None,
            metadata={
                "name": "echoGlobalElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGlobalElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoHexBinaryElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoHexBinaryElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_hex_binary_element: EchoHexBinaryElement = field(
            metadata={
                "name": "echoHexBinaryElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoHexBinaryElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoHexBinaryElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_hex_binary_element: EchoHexBinaryElement | None = field(
            default=None,
            metadata={
                "name": "echoHexBinaryElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoHexBinaryElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoIdattributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdattributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_idattribute: EchoIdattribute = field(
            metadata={
                "name": "echoIDAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIdattributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdattributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_idattribute: EchoIdattribute | None = field(
            default=None,
            metadata={
                "name": "echoIDAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoIdattributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoIdelementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdelementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_idelement: EchoIdelement = field(
            metadata={
                "name": "echoIDElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIdelementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdelementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_idelement: EchoIdelement | None = field(
            default=None,
            metadata={
                "name": "echoIDElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoIdelementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoIdrefattributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdrefattributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_idrefattribute: EchoIdrefattribute = field(
            metadata={
                "name": "echoIDREFAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIdrefattributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdrefattributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_idrefattribute: EchoIdrefattribute | None = field(
            default=None,
            metadata={
                "name": "echoIDREFAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoIdrefattributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoIdrefelementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdrefelementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_idrefelement: EchoIdrefelement = field(
            metadata={
                "name": "echoIDREFElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIdrefelementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdrefelementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_idrefelement: EchoIdrefelement | None = field(
            default=None,
            metadata={
                "name": "echoIDREFElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoIdrefelementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoIdrefsattributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdrefsattributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_idrefsattribute: EchoIdrefsattribute = field(
            metadata={
                "name": "echoIDREFSAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIdrefsattributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdrefsattributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_idrefsattribute: EchoIdrefsattribute | None = field(
            default=None,
            metadata={
                "name": "echoIDREFSAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoIdrefsattributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoIdrefselementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdrefselementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_idrefselement: EchoIdrefselement = field(
            metadata={
                "name": "echoIDREFSElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIdrefselementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdrefselementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_idrefselement: EchoIdrefselement | None = field(
            default=None,
            metadata={
                "name": "echoIDREFSElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoIdrefselementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoIdentifierNameInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdentifierNameInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_identifier_name: EchoIdentifierName = field(
            metadata={
                "name": "echoIdentifierName",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIdentifierNameOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdentifierNameOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_identifier_name: EchoIdentifierName | None = field(
            default=None,
            metadata={
                "name": "echoIdentifierName",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoIdentifierNameOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoIntElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_int_element: EchoIntElement = field(
            metadata={
                "name": "echoIntElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIntElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_int_element: EchoIntElement | None = field(
            default=None,
            metadata={
                "name": "echoIntElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoIntElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoIntSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_int_simple_type_pattern: EchoIntSimpleTypePattern = field(
            metadata={
                "name": "echoIntSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIntSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_int_simple_type_pattern: EchoIntSimpleTypePattern | None = field(
            default=None,
            metadata={
                "name": "echoIntSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoIntSimpleTypePatternOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoIntegerElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntegerElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_integer_element: EchoIntegerElement = field(
            metadata={
                "name": "echoIntegerElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIntegerElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntegerElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_integer_element: EchoIntegerElement | None = field(
            default=None,
            metadata={
                "name": "echoIntegerElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoIntegerElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoIntegerSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntegerSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_integer_simple_type_pattern: EchoIntegerSimpleTypePattern = field(
            metadata={
                "name": "echoIntegerSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIntegerSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntegerSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_integer_simple_type_pattern: (
            EchoIntegerSimpleTypePattern | None
        ) = field(
            default=None,
            metadata={
                "name": "echoIntegerSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoIntegerSimpleTypePatternOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoLanguageElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLanguageElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_language_element: EchoLanguageElement = field(
            metadata={
                "name": "echoLanguageElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoLanguageElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLanguageElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_language_element: EchoLanguageElement | None = field(
            default=None,
            metadata={
                "name": "echoLanguageElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoLanguageElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoListInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoListInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_list: EchoList = field(
            metadata={
                "name": "echoList",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoListOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoListOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_list: EchoList | None = field(
            default=None,
            metadata={
                "name": "echoList",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoListOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoLongElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLongElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_long_element: EchoLongElement = field(
            metadata={
                "name": "echoLongElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoLongElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLongElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_long_element: EchoLongElement | None = field(
            default=None,
            metadata={
                "name": "echoLongElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoLongElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoLongSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLongSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_long_simple_type_pattern: EchoLongSimpleTypePattern = field(
            metadata={
                "name": "echoLongSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoLongSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLongSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_long_simple_type_pattern: EchoLongSimpleTypePattern | None = (
            field(
                default=None,
                metadata={
                    "name": "echoLongSimpleTypePattern",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoLongSimpleTypePatternOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNcnameAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNcnameAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_ncname_attribute: EchoNcnameAttribute = field(
            metadata={
                "name": "echoNCNameAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNcnameAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNcnameAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_ncname_attribute: EchoNcnameAttribute | None = field(
            default=None,
            metadata={
                "name": "echoNCNameAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoNcnameAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNcnameElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNcnameElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_ncname_element: EchoNcnameElement = field(
            metadata={
                "name": "echoNCNameElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNcnameElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNcnameElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_ncname_element: EchoNcnameElement | None = field(
            default=None,
            metadata={
                "name": "echoNCNameElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoNcnameElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNmtokenattributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNmtokenattributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nmtokenattribute: EchoNmtokenattribute = field(
            metadata={
                "name": "echoNMTOKENAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNmtokenattributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNmtokenattributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nmtokenattribute: EchoNmtokenattribute | None = field(
            default=None,
            metadata={
                "name": "echoNMTOKENAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoNmtokenattributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNmtokenelementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNmtokenelementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nmtokenelement: EchoNmtokenelement = field(
            metadata={
                "name": "echoNMTOKENElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNmtokenelementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNmtokenelementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nmtokenelement: EchoNmtokenelement | None = field(
            default=None,
            metadata={
                "name": "echoNMTOKENElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoNmtokenelementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNmtokensattributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNmtokensattributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nmtokensattribute: EchoNmtokensattribute = field(
            metadata={
                "name": "echoNMTOKENSAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNmtokensattributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNmtokensattributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nmtokensattribute: EchoNmtokensattribute | None = field(
            default=None,
            metadata={
                "name": "echoNMTOKENSAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoNmtokensattributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNmtokenselementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNmtokenselementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nmtokenselement: EchoNmtokenselement = field(
            metadata={
                "name": "echoNMTOKENSElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNmtokenselementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNmtokenselementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nmtokenselement: EchoNmtokenselement | None = field(
            default=None,
            metadata={
                "name": "echoNMTOKENSElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoNmtokenselementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNameElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNameElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_name_element: EchoNameElement = field(
            metadata={
                "name": "echoNameElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNameElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNameElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_name_element: EchoNameElement | None = field(
            default=None,
            metadata={
                "name": "echoNameElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoNameElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNegativeIntegerElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNegativeIntegerElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_negative_integer_element: EchoNegativeIntegerElement = field(
            metadata={
                "name": "echoNegativeIntegerElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNegativeIntegerElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNegativeIntegerElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_negative_integer_element: EchoNegativeIntegerElement | None = (
            field(
                default=None,
                metadata={
                    "name": "echoNegativeIntegerElement",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoNegativeIntegerElementOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNonIdentifierNameInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNonIdentifierNameInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_non_identifier_name: EchoNonIdentifierName = field(
            metadata={
                "name": "echoNonIdentifierName",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNonIdentifierNameOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNonIdentifierNameOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_non_identifier_name: EchoNonIdentifierName | None = field(
            default=None,
            metadata={
                "name": "echoNonIdentifierName",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoNonIdentifierNameOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNonNegativeIntegerElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNonNegativeIntegerElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_non_negative_integer_element: EchoNonNegativeIntegerElement = field(
            metadata={
                "name": "echoNonNegativeIntegerElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNonNegativeIntegerElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNonNegativeIntegerElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_non_negative_integer_element: (
            EchoNonNegativeIntegerElement | None
        ) = field(
            default=None,
            metadata={
                "name": "echoNonNegativeIntegerElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoNonNegativeIntegerElementOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNonNegativeIntegerSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNonNegativeIntegerSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_non_negative_integer_simple_type_pattern: EchoNonNegativeIntegerSimpleTypePattern = field(
            metadata={
                "name": "echoNonNegativeIntegerSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNonNegativeIntegerSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNonNegativeIntegerSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_non_negative_integer_simple_type_pattern: (
            EchoNonNegativeIntegerSimpleTypePattern | None
        ) = field(
            default=None,
            metadata={
                "name": "echoNonNegativeIntegerSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoNonNegativeIntegerSimpleTypePatternOutput.Body.Fault
            | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNonPositiveIntegerElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNonPositiveIntegerElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_non_positive_integer_element: EchoNonPositiveIntegerElement = field(
            metadata={
                "name": "echoNonPositiveIntegerElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNonPositiveIntegerElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNonPositiveIntegerElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_non_positive_integer_element: (
            EchoNonPositiveIntegerElement | None
        ) = field(
            default=None,
            metadata={
                "name": "echoNonPositiveIntegerElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoNonPositiveIntegerElementOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNormalizedStringElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNormalizedStringElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_normalized_string_element: EchoNormalizedStringElement = field(
            metadata={
                "name": "echoNormalizedStringElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNormalizedStringElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNormalizedStringElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_normalized_string_element: EchoNormalizedStringElement | None = (
            field(
                default=None,
                metadata={
                    "name": "echoNormalizedStringElement",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoNormalizedStringElementOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoPositiveIntegerElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoPositiveIntegerElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_positive_integer_element: EchoPositiveIntegerElement = field(
            metadata={
                "name": "echoPositiveIntegerElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoPositiveIntegerElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoPositiveIntegerElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_positive_integer_element: EchoPositiveIntegerElement | None = (
            field(
                default=None,
                metadata={
                    "name": "echoPositiveIntegerElement",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoPositiveIntegerElementOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoPositiveIntegerSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoPositiveIntegerSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_positive_integer_simple_type_pattern: EchoPositiveIntegerSimpleTypePattern = field(
            metadata={
                "name": "echoPositiveIntegerSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoPositiveIntegerSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoPositiveIntegerSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_positive_integer_simple_type_pattern: (
            EchoPositiveIntegerSimpleTypePattern | None
        ) = field(
            default=None,
            metadata={
                "name": "echoPositiveIntegerSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoPositiveIntegerSimpleTypePatternOutput.Body.Fault
            | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoQnameAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoQnameAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_qname_attribute: EchoQnameAttribute = field(
            metadata={
                "name": "echoQNameAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoQnameAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoQnameAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_qname_attribute: EchoQnameAttribute | None = field(
            default=None,
            metadata={
                "name": "echoQNameAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoQnameAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoQnameElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoQnameElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_qname_element: EchoQnameElement = field(
            metadata={
                "name": "echoQNameElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoQnameElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoQnameElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_qname_element: EchoQnameElement | None = field(
            default=None,
            metadata={
                "name": "echoQNameElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoQnameElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedLengthInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedLengthInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_length: EchoRestrictedLength = field(
            metadata={
                "name": "echoRestrictedLength",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedLengthOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedLengthOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_length: EchoRestrictedLength | None = field(
            default=None,
            metadata={
                "name": "echoRestrictedLength",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoRestrictedLengthOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedMaxExclusiveInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedMaxExclusiveInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_max_exclusive: EchoRestrictedMaxExclusive = field(
            metadata={
                "name": "echoRestrictedMaxExclusive",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedMaxExclusiveOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedMaxExclusiveOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_max_exclusive: EchoRestrictedMaxExclusive | None = (
            field(
                default=None,
                metadata={
                    "name": "echoRestrictedMaxExclusive",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoRestrictedMaxExclusiveOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedMaxInclusiveInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedMaxInclusiveInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_max_inclusive: EchoRestrictedMaxInclusive = field(
            metadata={
                "name": "echoRestrictedMaxInclusive",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedMaxInclusiveOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedMaxInclusiveOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_max_inclusive: EchoRestrictedMaxInclusive | None = (
            field(
                default=None,
                metadata={
                    "name": "echoRestrictedMaxInclusive",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoRestrictedMaxInclusiveOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedMaxLengthInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedMaxLengthInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_max_length: EchoRestrictedMaxLength = field(
            metadata={
                "name": "echoRestrictedMaxLength",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedMaxLengthOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedMaxLengthOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_max_length: EchoRestrictedMaxLength | None = field(
            default=None,
            metadata={
                "name": "echoRestrictedMaxLength",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoRestrictedMaxLengthOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedMinExclusiveInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedMinExclusiveInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_min_exclusive: EchoRestrictedMinExclusive = field(
            metadata={
                "name": "echoRestrictedMinExclusive",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedMinExclusiveOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedMinExclusiveOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_min_exclusive: EchoRestrictedMinExclusive | None = (
            field(
                default=None,
                metadata={
                    "name": "echoRestrictedMinExclusive",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoRestrictedMinExclusiveOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedMinInclusiveInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedMinInclusiveInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_min_inclusive: EchoRestrictedMinInclusive = field(
            metadata={
                "name": "echoRestrictedMinInclusive",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedMinInclusiveOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedMinInclusiveOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_min_inclusive: EchoRestrictedMinInclusive | None = (
            field(
                default=None,
                metadata={
                    "name": "echoRestrictedMinInclusive",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoRestrictedMinInclusiveOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedMinLengthInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedMinLengthInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_min_length: EchoRestrictedMinLength = field(
            metadata={
                "name": "echoRestrictedMinLength",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedMinLengthOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedMinLengthOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_min_length: EchoRestrictedMinLength | None = field(
            default=None,
            metadata={
                "name": "echoRestrictedMinLength",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoRestrictedMinLengthOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedStringMaxLengthInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedStringMaxLengthInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_string_max_length: EchoRestrictedStringMaxLength = field(
            metadata={
                "name": "echoRestrictedStringMaxLength",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedStringMaxLengthOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedStringMaxLengthOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_string_max_length: (
            EchoRestrictedStringMaxLength | None
        ) = field(
            default=None,
            metadata={
                "name": "echoRestrictedStringMaxLength",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoRestrictedStringMaxLengthOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedStringMinLengthInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedStringMinLengthInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_string_min_length: EchoRestrictedStringMinLength = field(
            metadata={
                "name": "echoRestrictedStringMinLength",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedStringMinLengthOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedStringMinLengthOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_string_min_length: (
            EchoRestrictedStringMinLength | None
        ) = field(
            default=None,
            metadata={
                "name": "echoRestrictedStringMinLength",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoRestrictedStringMinLengthOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedStringMinMaxLengthInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedStringMinMaxLengthInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_string_min_max_length: EchoRestrictedStringMinMaxLength = field(
            metadata={
                "name": "echoRestrictedStringMinMaxLength",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoRestrictedStringMinMaxLengthOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoRestrictedStringMinMaxLengthOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_restricted_string_min_max_length: (
            EchoRestrictedStringMinMaxLength | None
        ) = field(
            default=None,
            metadata={
                "name": "echoRestrictedStringMinMaxLength",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoRestrictedStringMinMaxLengthOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoShortElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoShortElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_short_element: EchoShortElement = field(
            metadata={
                "name": "echoShortElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoShortElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoShortElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_short_element: EchoShortElement | None = field(
            default=None,
            metadata={
                "name": "echoShortElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoShortElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoShortSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoShortSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_short_simple_type_pattern: EchoShortSimpleTypePattern = field(
            metadata={
                "name": "echoShortSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoShortSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoShortSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_short_simple_type_pattern: EchoShortSimpleTypePattern | None = (
            field(
                default=None,
                metadata={
                    "name": "echoShortSimpleTypePattern",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoShortSimpleTypePatternOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoSimpleTypeRenamedInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSimpleTypeRenamedInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_simple_type_renamed: EchoSimpleTypeRenamed = field(
            metadata={
                "name": "echoSimpleTypeRenamed",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSimpleTypeRenamedOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSimpleTypeRenamedOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_simple_type_renamed: EchoSimpleTypeRenamed | None = field(
            default=None,
            metadata={
                "name": "echoSimpleTypeRenamed",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoSimpleTypeRenamedOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoStringElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoStringElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_string_element: EchoStringElement = field(
            metadata={
                "name": "echoStringElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoStringElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoStringElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_string_element: EchoStringElement | None = field(
            default=None,
            metadata={
                "name": "echoStringElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoStringElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoStringSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoStringSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_string_simple_type_pattern: EchoStringSimpleTypePattern = field(
            metadata={
                "name": "echoStringSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoStringSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoStringSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_string_simple_type_pattern: EchoStringSimpleTypePattern | None = (
            field(
                default=None,
                metadata={
                    "name": "echoStringSimpleTypePattern",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoStringSimpleTypePatternOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoTimeElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoTimeElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_time_element: EchoTimeElement = field(
            metadata={
                "name": "echoTimeElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoTimeElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoTimeElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_time_element: EchoTimeElement | None = field(
            default=None,
            metadata={
                "name": "echoTimeElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoTimeElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoTokenElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoTokenElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_token_element: EchoTokenElement = field(
            metadata={
                "name": "echoTokenElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoTokenElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoTokenElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_token_element: EchoTokenElement | None = field(
            default=None,
            metadata={
                "name": "echoTokenElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoTokenElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoTokenSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoTokenSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_token_simple_type_pattern: EchoTokenSimpleTypePattern = field(
            metadata={
                "name": "echoTokenSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoTokenSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoTokenSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_token_simple_type_pattern: EchoTokenSimpleTypePattern | None = (
            field(
                default=None,
                metadata={
                    "name": "echoTokenSimpleTypePattern",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoTokenSimpleTypePatternOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoUnionDateStringInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnionDateStringInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_union_date_string: EchoUnionDateString = field(
            metadata={
                "name": "echoUnionDateString",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnionDateStringOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnionDateStringOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_union_date_string: EchoUnionDateString | None = field(
            default=None,
            metadata={
                "name": "echoUnionDateString",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoUnionDateStringOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoUnionMemberTypesInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnionMemberTypesInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_union_member_types: EchoUnionMemberTypes = field(
            metadata={
                "name": "echoUnionMemberTypes",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnionMemberTypesOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnionMemberTypesOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_union_member_types: EchoUnionMemberTypes | None = field(
            default=None,
            metadata={
                "name": "echoUnionMemberTypes",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoUnionMemberTypesOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoUnionSimpleAndMemberTypesInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnionSimpleAndMemberTypesInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_union_simple_and_member_types: EchoUnionSimpleAndMemberTypes = field(
            metadata={
                "name": "echoUnionSimpleAndMemberTypes",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnionSimpleAndMemberTypesOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnionSimpleAndMemberTypesOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_union_simple_and_member_types: (
            EchoUnionSimpleAndMemberTypes | None
        ) = field(
            default=None,
            metadata={
                "name": "echoUnionSimpleAndMemberTypes",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoUnionSimpleAndMemberTypesOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoUnionSimpleDateStringInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnionSimpleDateStringInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_union_simple_date_string: EchoUnionSimpleDateString = field(
            metadata={
                "name": "echoUnionSimpleDateString",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnionSimpleDateStringOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnionSimpleDateStringOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_union_simple_date_string: EchoUnionSimpleDateString | None = (
            field(
                default=None,
                metadata={
                    "name": "echoUnionSimpleDateString",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoUnionSimpleDateStringOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedByteElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedByteElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_byte_element: EchoUnsignedByteElement = field(
            metadata={
                "name": "echoUnsignedByteElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedByteElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedByteElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_byte_element: EchoUnsignedByteElement | None = field(
            default=None,
            metadata={
                "name": "echoUnsignedByteElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoUnsignedByteElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedIntElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedIntElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_int_element: EchoUnsignedIntElement = field(
            metadata={
                "name": "echoUnsignedIntElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedIntElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedIntElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_int_element: EchoUnsignedIntElement | None = field(
            default=None,
            metadata={
                "name": "echoUnsignedIntElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoUnsignedIntElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedIntSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedIntSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_int_simple_type_pattern: EchoUnsignedIntSimpleTypePattern = field(
            metadata={
                "name": "echoUnsignedIntSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedIntSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedIntSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_int_simple_type_pattern: (
            EchoUnsignedIntSimpleTypePattern | None
        ) = field(
            default=None,
            metadata={
                "name": "echoUnsignedIntSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoUnsignedIntSimpleTypePatternOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedLongElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedLongElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_long_element: EchoUnsignedLongElement = field(
            metadata={
                "name": "echoUnsignedLongElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedLongElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedLongElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_long_element: EchoUnsignedLongElement | None = field(
            default=None,
            metadata={
                "name": "echoUnsignedLongElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoUnsignedLongElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedLongSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedLongSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_long_simple_type_pattern: EchoUnsignedLongSimpleTypePattern = field(
            metadata={
                "name": "echoUnsignedLongSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedLongSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedLongSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_long_simple_type_pattern: (
            EchoUnsignedLongSimpleTypePattern | None
        ) = field(
            default=None,
            metadata={
                "name": "echoUnsignedLongSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoUnsignedLongSimpleTypePatternOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedShortElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedShortElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_short_element: EchoUnsignedShortElement = field(
            metadata={
                "name": "echoUnsignedShortElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedShortElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedShortElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_short_element: EchoUnsignedShortElement | None = field(
            default=None,
            metadata={
                "name": "echoUnsignedShortElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoUnsignedShortElementOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedShortSimpleTypePatternInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedShortSimpleTypePatternInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_short_simple_type_pattern: EchoUnsignedShortSimpleTypePattern = field(
            metadata={
                "name": "echoUnsignedShortSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedShortSimpleTypePatternOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedShortSimpleTypePatternOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_short_simple_type_pattern: (
            EchoUnsignedShortSimpleTypePattern | None
        ) = field(
            default=None,
            metadata={
                "name": "echoUnsignedShortSimpleTypePattern",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoUnsignedShortSimpleTypePatternOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class Assembly(Assembly1):
    class Meta:
        name = "assembly"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ComplexTypeAttributeExtension(ComplexTypeAttributeExtension1):
    class Meta:
        name = "complexTypeAttributeExtension"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ComplexTypeSequenceExtension(ComplexTypeSequenceExtension1):
    class Meta:
        name = "complexTypeSequenceExtension"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class CustomerName(CustomerName1):
    class Meta:
        name = "customerName"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class EchoAllElement:
    class Meta:
        name = "echoAllElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    all_element: AllElement = field(
        metadata={
            "name": "allElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAnyAttributeLax:
    class Meta:
        name = "echoAnyAttributeLax"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_attribute_lax: AnyAttributeLax = field(
        metadata={
            "name": "anyAttributeLax",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAnyAttributeOtherLax:
    class Meta:
        name = "echoAnyAttributeOtherLax"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_attribute_other_lax: AnyAttributeOtherLax = field(
        metadata={
            "name": "anyAttributeOtherLax",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAnyAttributeOtherSkip:
    class Meta:
        name = "echoAnyAttributeOtherSkip"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_attribute_other_skip: AnyAttributeOtherSkip = field(
        metadata={
            "name": "anyAttributeOtherSkip",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAnyAttributeOtherStrict:
    class Meta:
        name = "echoAnyAttributeOtherStrict"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_attribute_other_strict: AnyAttributeOtherStrict = field(
        metadata={
            "name": "anyAttributeOtherStrict",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAnyAttributeSkip:
    class Meta:
        name = "echoAnyAttributeSkip"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_attribute_skip: AnyAttributeSkip = field(
        metadata={
            "name": "anyAttributeSkip",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAnyAttributeStrict:
    class Meta:
        name = "echoAnyAttributeStrict"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_attribute_strict: AnyAttributeStrict = field(
        metadata={
            "name": "anyAttributeStrict",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAnySimpleTypeAttribute:
    class Meta:
        name = "echoAnySimpleTypeAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_simple_type_attribute: AnySimpleTypeAttribute = field(
        metadata={
            "name": "anySimpleTypeAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAnyUriattribute:
    class Meta:
        name = "echoAnyURIAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    any_uriattribute: AnyUriattribute = field(
        metadata={
            "name": "anyURIAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAttributeDefault:
    class Meta:
        name = "echoAttributeDefault"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    attribute_default: AttributeDefault = field(
        metadata={
            "name": "attributeDefault",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAttributeElementNameClash:
    class Meta:
        name = "echoAttributeElementNameClash"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    client_details: ClientDetails = field(
        metadata={
            "name": "clientDetails",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAttributeFixed:
    class Meta:
        name = "echoAttributeFixed"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    attribute_fixed: AttributeFixed = field(
        metadata={
            "name": "attributeFixed",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAttributeFormQualified:
    class Meta:
        name = "echoAttributeFormQualified"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    attribute_form_qualified: AttributeFormQualified = field(
        metadata={
            "name": "attributeFormQualified",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAttributeFormUnqualified:
    class Meta:
        name = "echoAttributeFormUnqualified"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    attribute_form_unqualified: AttributeFormUnqualified = field(
        metadata={
            "name": "attributeFormUnqualified",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAttributeGroup:
    class Meta:
        name = "echoAttributeGroup"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    attribute_group: AttributeGroup = field(
        metadata={
            "name": "attributeGroup",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAttributeOptional:
    class Meta:
        name = "echoAttributeOptional"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    attribute_optional: AttributeOptional = field(
        metadata={
            "name": "attributeOptional",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAttributeReference:
    class Meta:
        name = "echoAttributeReference"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    client_name: ClientName = field(
        metadata={
            "name": "clientName",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAttributeRequired:
    class Meta:
        name = "echoAttributeRequired"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    attribute_required: AttributeRequired = field(
        metadata={
            "name": "attributeRequired",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoAttributeTypeReference:
    class Meta:
        name = "echoAttributeTypeReference"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    attribute_type_reference: AttributeTypeReference = field(
        metadata={
            "name": "attributeTypeReference",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoBareVector:
    class Meta:
        name = "echoBareVector"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    bare_vector: BareVector = field(
        metadata={
            "name": "bareVector",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoBase64BinaryAttribute:
    class Meta:
        name = "echoBase64BinaryAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    base64_binary_attribute: Base64BinaryAttribute = field(
        metadata={
            "name": "base64BinaryAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoBooleanAttribute:
    class Meta:
        name = "echoBooleanAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    boolean_attribute: BooleanAttribute = field(
        metadata={
            "name": "booleanAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoByteAttribute:
    class Meta:
        name = "echoByteAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    byte_attribute: ByteAttribute = field(
        metadata={
            "name": "byteAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoChoiceChoice:
    class Meta:
        name = "echoChoiceChoice"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    choice_choice: ChoiceChoice = field(
        metadata={
            "name": "choiceChoice",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoChoiceElement:
    class Meta:
        name = "echoChoiceElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    choice_element: ChoiceElement = field(
        metadata={
            "name": "choiceElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoChoiceMaxOccursFinite:
    class Meta:
        name = "echoChoiceMaxOccursFinite"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    choice_max_occurs_finite: ChoiceMaxOccursFinite = field(
        metadata={
            "name": "choiceMaxOccursFinite",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoChoiceMaxOccursUnbounded:
    class Meta:
        name = "echoChoiceMaxOccursUnbounded"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    choice_max_occurs_unbounded: ChoiceMaxOccursUnbounded = field(
        metadata={
            "name": "choiceMaxOccursUnbounded",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoChoiceMinOccurs0:
    class Meta:
        name = "echoChoiceMinOccurs0"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    choice_min_occurs0: ChoiceMinOccurs0 = field(
        metadata={
            "name": "choiceMinOccurs0",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoChoiceMinOccursFinite:
    class Meta:
        name = "echoChoiceMinOccursFinite"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    choice_min_occurs_finite: ChoiceMinOccursFinite = field(
        metadata={
            "name": "choiceMinOccursFinite",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoChoiceSequence:
    class Meta:
        name = "echoChoiceSequence"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    choice_sequence: ChoiceSequence = field(
        metadata={
            "name": "choiceSequence",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoComplexTypeAll:
    class Meta:
        name = "echoComplexTypeAll"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    complex_type_all: ComplexTypeAll = field(
        metadata={
            "name": "complexTypeAll",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoComplexTypeAnyAttribute:
    class Meta:
        name = "echoComplexTypeAnyAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    complex_type_any_attribute: ComplexTypeAnyAttribute = field(
        metadata={
            "name": "complexTypeAnyAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoComplexTypeAttribute:
    class Meta:
        name = "echoComplexTypeAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    complex_type_attribute: ComplexTypeAttribute = field(
        metadata={
            "name": "complexTypeAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoComplexTypeChoice:
    class Meta:
        name = "echoComplexTypeChoice"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    fruit: Fruit = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoComplexTypeConcrete:
    class Meta:
        name = "echoComplexTypeConcrete"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    complex_type_concrete: ComplexTypeConcrete = field(
        metadata={
            "name": "complexTypeConcrete",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoComplexTypeOnlyAttributeGroup:
    class Meta:
        name = "echoComplexTypeOnlyAttributeGroup"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    complex_type_only_attribute_group: ComplexTypeOnlyAttributeGroup = field(
        metadata={
            "name": "complexTypeOnlyAttributeGroup",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoComplexTypeOnlyAttributes:
    class Meta:
        name = "echoComplexTypeOnlyAttributes"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    complex_type_only_attributes: ComplexTypeOnlyAttributes = field(
        metadata={
            "name": "complexTypeOnlyAttributes",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoComplexTypeSequence:
    class Meta:
        name = "echoComplexTypeSequence"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    complex_type_sequence: ComplexTypeSequence = field(
        metadata={
            "name": "complexTypeSequence",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDateAttribute:
    class Meta:
        name = "echoDateAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    date_attribute: DateAttribute = field(
        metadata={
            "name": "dateAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDateTimeAttribute:
    class Meta:
        name = "echoDateTimeAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    date_time_attribute: DateTimeAttribute = field(
        metadata={
            "name": "dateTimeAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDecimalAttribute:
    class Meta:
        name = "echoDecimalAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    decimal_attribute: DecimalAttribute = field(
        metadata={
            "name": "decimalAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDecimalEnumerationType:
    class Meta:
        name = "echoDecimalEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    decimal_enumeration_type: DecimalEnumerationType = field(
        metadata={
            "name": "decimalEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDoubleAttribute:
    class Meta:
        name = "echoDoubleAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    double_attribute: DoubleAttribute = field(
        metadata={
            "name": "doubleAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDoubleEnumerationType:
    class Meta:
        name = "echoDoubleEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    double_enumeration_type: DoubleEnumerationType = field(
        metadata={
            "name": "doubleEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoDurationAttribute:
    class Meta:
        name = "echoDurationAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    duration_attribute: DurationAttribute = field(
        metadata={
            "name": "durationAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementDefault:
    class Meta:
        name = "echoElementDefault"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    element_default: ElementDefault = field(
        metadata={
            "name": "elementDefault",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementFormQualified:
    class Meta:
        name = "echoElementFormQualified"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    element_form_qualified: ElementFormQualified = field(
        metadata={
            "name": "elementFormQualified",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementFormUnqualified:
    class Meta:
        name = "echoElementFormUnqualified"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    element_form_unqualified: ElementFormUnqualified = field(
        metadata={
            "name": "elementFormUnqualified",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementGroup:
    class Meta:
        name = "echoElementGroup"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    element_group: ElementGroup = field(
        metadata={
            "name": "elementGroup",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementMaxOccurs1:
    class Meta:
        name = "echoElementMaxOccurs1"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    element_max_occurs1: ElementMaxOccurs1 = field(
        metadata={
            "name": "elementMaxOccurs1",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementMaxOccursFinite:
    class Meta:
        name = "echoElementMaxOccursFinite"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    summer: Summer = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementMaxOccursUnbounded:
    class Meta:
        name = "echoElementMaxOccursUnbounded"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    publications: Publications = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementMinOccurs0:
    class Meta:
        name = "echoElementMinOccurs0"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    element_min_occurs0: ElementMinOccurs0 = field(
        metadata={
            "name": "elementMinOccurs0",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementMinOccurs0MaxOccursFinite:
    class Meta:
        name = "echoElementMinOccurs0MaxOccursFinite"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    color_list: ColorList = field(
        metadata={
            "name": "colorList",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementMinOccurs0MaxOccursUnbounded:
    class Meta:
        name = "echoElementMinOccurs0MaxOccursUnbounded"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    duration_list: DurationList = field(
        metadata={
            "name": "durationList",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementMinOccurs1:
    class Meta:
        name = "echoElementMinOccurs1"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    element_min_occurs1: ElementMinOccurs1 = field(
        metadata={
            "name": "elementMinOccurs1",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementMinOccurs1MaxOccursUnbounded:
    class Meta:
        name = "echoElementMinOccurs1MaxOccursUnbounded"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    age_list: AgeList = field(
        metadata={
            "name": "ageList",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementMinOccurs2MaxOccurs2:
    class Meta:
        name = "echoElementMinOccurs2MaxOccurs2"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    item_colors2: ItemColors2 = field(
        metadata={
            "name": "itemColors2",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementMinOccurs2OrMore:
    class Meta:
        name = "echoElementMinOccurs2orMore"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    item_colors: ItemColors = field(
        metadata={
            "name": "itemColors",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementMinOccursFinite:
    class Meta:
        name = "echoElementMinOccursFinite"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    element_min_occurs_finite: ElementMinOccursFinite = field(
        metadata={
            "name": "elementMinOccursFinite",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoExtendedSimpleContent:
    class Meta:
        name = "echoExtendedSimpleContent"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    extended_simple_content: ExtendedSimpleContent = field(
        metadata={
            "name": "extendedSimpleContent",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoExtendedSimpleType:
    class Meta:
        name = "echoExtendedSimpleType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    extended_simple_type: ExtendedSimpleType = field(
        metadata={
            "name": "extendedSimpleType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoFloatAttribute:
    class Meta:
        name = "echoFloatAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    float_attribute: FloatAttribute = field(
        metadata={
            "name": "floatAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoFloatEnumerationType:
    class Meta:
        name = "echoFloatEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    float_enumeration_type: FloatEnumerationType = field(
        metadata={
            "name": "floatEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGdayAttribute:
    class Meta:
        name = "echoGDayAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    g_day_attribute: GDayAttribute = field(
        metadata={
            "name": "gDayAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGmonthAttribute:
    class Meta:
        name = "echoGMonthAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    g_month_attribute: GMonthAttribute = field(
        metadata={
            "name": "gMonthAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGmonthDayAttribute:
    class Meta:
        name = "echoGMonthDayAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    g_month_day_attribute: GMonthDayAttribute = field(
        metadata={
            "name": "gMonthDayAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGyearAttribute:
    class Meta:
        name = "echoGYearAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    g_year_attribute: GYearAttribute = field(
        metadata={
            "name": "gYearAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGyearMonthAttribute:
    class Meta:
        name = "echoGYearMonthAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    g_year_month_attribute: GYearMonthAttribute = field(
        metadata={
            "name": "gYearMonthAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalAttribute:
    class Meta:
        name = "echoGlobalAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_attribute: GlobalAttribute = field(
        metadata={
            "name": "globalAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalComplexType:
    class Meta:
        name = "echoGlobalComplexType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_complex_type: GlobalComplexType = field(
        metadata={
            "name": "globalComplexType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalComplexTypeBlock:
    class Meta:
        name = "echoGlobalComplexTypeBlock"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_complex_type_block: GlobalComplexTypeBlock = field(
        metadata={
            "name": "globalComplexTypeBlock",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalComplexTypeEmptyExtension:
    class Meta:
        name = "echoGlobalComplexTypeEmptyExtension"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_complex_type_empty_extension: GlobalComplexTypeEmptyExtension = (
        field(
            metadata={
                "name": "globalComplexTypeEmptyExtension",
                "type": "Element",
            }
        )
    )


@dataclass(kw_only=True)
class EchoGlobalElementSimpleType:
    class Meta:
        name = "echoGlobalElementSimpleType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_element_simple_type: GlobalElementSimpleType = field(
        metadata={
            "name": "globalElementSimpleType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalSimpleType:
    class Meta:
        name = "echoGlobalSimpleType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_simple_type: GlobalSimpleType = field(
        metadata={
            "name": "globalSimpleType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoHexBinaryAttribute:
    class Meta:
        name = "echoHexBinaryAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    hex_binary_attribute: HexBinaryAttribute = field(
        metadata={
            "name": "hexBinaryAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoId:
    class Meta:
        name = "echoId"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    id_example: IdExample = field(
        metadata={
            "name": "idExample",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoIntAttribute:
    class Meta:
        name = "echoIntAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    int_attribute: IntAttribute = field(
        metadata={
            "name": "intAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoIntEnumerationType:
    class Meta:
        name = "echoIntEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    int_enumeration_type: IntEnumerationType = field(
        metadata={
            "name": "intEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoIntegerAttribute:
    class Meta:
        name = "echoIntegerAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    integer_attribute: IntegerAttribute = field(
        metadata={
            "name": "integerAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoIntegerEnumerationType:
    class Meta:
        name = "echoIntegerEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    integer_enumeration_type: IntegerEnumerationType = field(
        metadata={
            "name": "integerEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoLanguageAttribute:
    class Meta:
        name = "echoLanguageAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    language_attribute: LanguageAttribute = field(
        metadata={
            "name": "languageAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoLanguageEnumerationType:
    class Meta:
        name = "echoLanguageEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    language_enumeration_type: LanguageEnumerationType = field(
        metadata={
            "name": "languageEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoLocalElementComplexType:
    class Meta:
        name = "echoLocalElementComplexType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    local_element_complex_type: LocalElementComplexType = field(
        metadata={
            "name": "localElementComplexType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoLongAttribute:
    class Meta:
        name = "echoLongAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    long_attribute: LongAttribute = field(
        metadata={
            "name": "longAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoLongEnumerationType:
    class Meta:
        name = "echoLongEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    long_enumeration_type: LongEnumerationType = field(
        metadata={
            "name": "longEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoMaxOccurs1:
    class Meta:
        name = "echoMaxOccurs1"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    max_occurs1: MaxOccurs1 = field(
        metadata={
            "name": "maxOccurs1",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoMinOccurs1:
    class Meta:
        name = "echoMinOccurs1"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    min_occurs1: MinOccurs1 = field(
        metadata={
            "name": "minOccurs1",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoMixedComplexContent:
    class Meta:
        name = "echoMixedComplexContent"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    mixed_complex_content: MixedComplexContent = field(
        metadata={
            "name": "mixedComplexContent",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoMixedContentType:
    class Meta:
        name = "echoMixedContentType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    mixed_content_type: MixedContentType = field(
        metadata={
            "name": "mixedContentType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNmtokenenumerationType:
    class Meta:
        name = "echoNMTOKENEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    n_mtokenenumeration_type: NMtokenenumerationType = field(
        metadata={
            "name": "nMTOKENEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNameAttribute:
    class Meta:
        name = "echoNameAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    name_attribute: NameAttribute = field(
        metadata={
            "name": "nameAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNegativeIntegerAttribute:
    class Meta:
        name = "echoNegativeIntegerAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    negative_integer_attribute: NegativeIntegerAttribute = field(
        metadata={
            "name": "negativeIntegerAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNillableElement:
    class Meta:
        name = "echoNillableElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    nillable_middle_name: NillableMiddleName = field(
        metadata={
            "name": "nillableMiddleName",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNillableOptionalElement:
    class Meta:
        name = "echoNillableOptionalElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    nillable_optional_middle_name: NillableOptionalMiddleName = field(
        metadata={
            "name": "nillableOptionalMiddleName",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNonNegativeIntegerAttribute:
    class Meta:
        name = "echoNonNegativeIntegerAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    non_negative_integer_attribute: NonNegativeIntegerAttribute = field(
        metadata={
            "name": "nonNegativeIntegerAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNonNegativeIntegerEnumerationType:
    class Meta:
        name = "echoNonNegativeIntegerEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    non_negative_integer_enumeration_type: NonNegativeIntegerEnumerationType = field(
        metadata={
            "name": "nonNegativeIntegerEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNonPositiveIntegerAttribute:
    class Meta:
        name = "echoNonPositiveIntegerAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    non_positive_integer_attribute: NonPositiveIntegerAttribute = field(
        metadata={
            "name": "nonPositiveIntegerAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNormalizedStringAttribute:
    class Meta:
        name = "echoNormalizedStringAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    normalized_string_attribute: NormalizedStringAttribute = field(
        metadata={
            "name": "normalizedStringAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNotMixed:
    class Meta:
        name = "echoNotMixed"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    not_mixed: NotMixed = field(
        metadata={
            "name": "notMixed",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNotNillableElement:
    class Meta:
        name = "echoNotNillableElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    not_nillable_element: NotNillableElement = field(
        metadata={
            "name": "notNillableElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNullEnumerationType:
    class Meta:
        name = "echoNullEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    null_enumeration_type: NullEnumerationType = field(
        metadata={
            "name": "nullEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoPositiveIntegerAttribute:
    class Meta:
        name = "echoPositiveIntegerAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    positive_integer_attribute: PositiveIntegerAttribute = field(
        metadata={
            "name": "positiveIntegerAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoPositiveIntegerEnumerationType:
    class Meta:
        name = "echoPositiveIntegerEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    positive_integer_enumeration_type: PositiveIntegerEnumerationType = field(
        metadata={
            "name": "positiveIntegerEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoPrecisionDecimal:
    class Meta:
        name = "echoPrecisionDecimal"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    precision_decimal: PrecisionDecimal = field(
        metadata={
            "name": "precisionDecimal",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSequenceAnyStrict:
    class Meta:
        name = "echoSequenceAnyStrict"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    sequence_any_strict: SequenceAnyStrict = field(
        metadata={
            "name": "sequenceAnyStrict",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSequenceChoice:
    class Meta:
        name = "echoSequenceChoice"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    sequence_choice: SequenceChoice = field(
        metadata={
            "name": "sequenceChoice",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSequenceElement:
    class Meta:
        name = "echoSequenceElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    sequence_element: SequenceElement = field(
        metadata={
            "name": "sequenceElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSequenceMaxOccurs1:
    class Meta:
        name = "echoSequenceMaxOccurs1"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    my_age_details: MyAgeDetails = field(
        metadata={
            "name": "myAgeDetails",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSequenceMaxOccursFinite:
    class Meta:
        name = "echoSequenceMaxOccursFinite"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    winter: Winter = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSequenceMaxOccursUnbounded:
    class Meta:
        name = "echoSequenceMaxOccursUnbounded"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    book_publications: BookPublications = field(
        metadata={
            "name": "bookPublications",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSequenceMinOccurs0:
    class Meta:
        name = "echoSequenceMinOccurs0"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    sequence_min_occurs0: SequenceMinOccurs0 = field(
        metadata={
            "name": "sequenceMinOccurs0",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSequenceMinOccurs0MaxOccursUnbounded:
    class Meta:
        name = "echoSequenceMinOccurs0MaxOccursUnbounded"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    duration_list_sequence: DurationListSequence = field(
        metadata={
            "name": "durationListSequence",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSequenceMinOccurs1:
    class Meta:
        name = "echoSequenceMinOccurs1"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    sequence_min_occurs1: SequenceMinOccurs1 = field(
        metadata={
            "name": "sequenceMinOccurs1",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSequenceMinOccurs1MaxOccursUnbounded:
    class Meta:
        name = "echoSequenceMinOccurs1MaxOccursUnbounded"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    age_list_sequence: AgeListSequence = field(
        metadata={
            "name": "ageListSequence",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSequenceMinOccursFinite:
    class Meta:
        name = "echoSequenceMinOccursFinite"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    article_colors: ArticleColors = field(
        metadata={
            "name": "articleColors",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSequenceSequenceElement:
    class Meta:
        name = "echoSequenceSequenceElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    sequence_sequence_element: SequenceSequenceElement = field(
        metadata={
            "name": "sequenceSequenceElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSequenceSingleRepeatedElement:
    class Meta:
        name = "echoSequenceSingleRepeatedElement"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    sequence_single_repeated_element: SequenceSingleRepeatedElement = field(
        metadata={
            "name": "sequenceSingleRepeatedElement",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoShortAttribute:
    class Meta:
        name = "echoShortAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    short_attribute: ShortAttribute = field(
        metadata={
            "name": "shortAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoShortEnumerationType:
    class Meta:
        name = "echoShortEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    short_enumeration_type: ShortEnumerationType = field(
        metadata={
            "name": "shortEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSimpleContentAnyAttribute:
    class Meta:
        name = "echoSimpleContentAnyAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    simple_content_any_attribute: SimpleContentAnyAttribute = field(
        metadata={
            "name": "simpleContentAnyAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSimpleTypeAttributes:
    class Meta:
        name = "echoSimpleTypeAttributes"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    simple_type_attributes: SimpleTypeAttributes = field(
        metadata={
            "name": "simpleTypeAttributes",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSimpleTypeEnumerationType:
    class Meta:
        name = "echoSimpleTypeEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    simple_type_enumeration_type: SimpleTypeEnumerationType = field(
        metadata={
            "name": "simpleTypeEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoStringAttribute:
    class Meta:
        name = "echoStringAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    string_attribute: StringAttribute = field(
        metadata={
            "name": "stringAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoStringEnumerationType:
    class Meta:
        name = "echoStringEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    beatle: Beatle = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoSubstitutionGroup:
    class Meta:
        name = "echoSubstitutionGroup"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    substitution_element: SubstitutionElement | None = field(
        default=None,
        metadata={
            "name": "substitutionElement",
            "type": "Element",
        },
    )
    substitution_group: SubstitutionGroup | None = field(
        default=None,
        metadata={
            "name": "substitutionGroup",
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class EchoTimeAttribute:
    class Meta:
        name = "echoTimeAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    time_attribute: TimeAttribute = field(
        metadata={
            "name": "timeAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoTokenAttribute:
    class Meta:
        name = "echoTokenAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    token_attribute: TokenAttribute = field(
        metadata={
            "name": "tokenAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoTokenEnumerationType:
    class Meta:
        name = "echoTokenEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    token_enumeration_type: TokenEnumerationType = field(
        metadata={
            "name": "tokenEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnique:
    class Meta:
        name = "echoUnique"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    unique: Unique = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnsignedByteAttribute:
    class Meta:
        name = "echoUnsignedByteAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    unsigned_byte_attribute: UnsignedByteAttribute = field(
        metadata={
            "name": "unsignedByteAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnsignedIntAttribute:
    class Meta:
        name = "echoUnsignedIntAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    unsigned_int_attribute: UnsignedIntAttribute = field(
        metadata={
            "name": "unsignedIntAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnsignedIntEnumerationType:
    class Meta:
        name = "echoUnsignedIntEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    unsigned_int_enumeration_type: UnsignedIntEnumerationType = field(
        metadata={
            "name": "unsignedIntEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnsignedLongAttribute:
    class Meta:
        name = "echoUnsignedLongAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    unsigned_long_attribute: UnsignedLongAttribute = field(
        metadata={
            "name": "unsignedLongAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnsignedLongEnumerationType:
    class Meta:
        name = "echoUnsignedLongEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    unsigned_long_enumeration_type: UnsignedLongEnumerationType = field(
        metadata={
            "name": "unsignedLongEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnsignedShortAttribute:
    class Meta:
        name = "echoUnsignedShortAttribute"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    unsigned_short_attribute: UnsignedShortAttribute = field(
        metadata={
            "name": "unsignedShortAttribute",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoUnsignedShortEnumerationType:
    class Meta:
        name = "echoUnsignedShortEnumerationType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    unsigned_short_enumeration_type: UnsignedShortEnumerationType = field(
        metadata={
            "name": "unsignedShortEnumerationType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class ElementTypeReference(ElementTypeReference1):
    class Meta:
        name = "elementTypeReference"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ExtendedSequenceLax(ExtendedSequenceLax1):
    class Meta:
        name = "extendedSequenceLax"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ExtendedSequenceLaxAny(ExtendedSequenceLaxAny1):
    class Meta:
        name = "extendedSequenceLaxAny"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ExtendedSequenceLaxOther(ExtendedSequenceLaxOther1):
    class Meta:
        name = "extendedSequenceLaxOther"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ExtendedSequenceSkip(ExtendedSequenceSkip1):
    class Meta:
        name = "extendedSequenceSkip"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ExtendedSequenceSkipAny(ExtendedSequenceSkipAny1):
    class Meta:
        name = "extendedSequenceSkipAny"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ExtendedSequenceSkipOther(ExtendedSequenceSkipOther1):
    class Meta:
        name = "extendedSequenceSkipOther"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ExtendedSequenceStrict(ExtendedSequenceStrict1):
    class Meta:
        name = "extendedSequenceStrict"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ExtendedSequenceStrictAny(ExtendedSequenceStrictAny1):
    class Meta:
        name = "extendedSequenceStrictAny"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class ExtendedSequenceStrictOther(ExtendedSequenceStrictOther1):
    class Meta:
        name = "extendedSequenceStrictOther"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class GlobalAttributeSimpleType(GlobalAttributeSimpleTypeComplexType):
    class Meta:
        name = "globalAttributeSimpleType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class GlobalComplexTypeAbstract(GlobalComplexTypeAbstract1):
    class Meta:
        name = "globalComplexTypeAbstract"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class LocalAttributeSimpleType(LocalAttributeSimpleType1):
    class Meta:
        name = "localAttributeSimpleType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class LocalElementSimpleType(LocalElementSimpleType1):
    class Meta:
        name = "localElementSimpleType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class Mortgage(Mortgage1):
    class Meta:
        name = "mortgage"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class NestedSequenceElementList(NestedSequenceElementList1):
    class Meta:
        name = "nestedSequenceElementList"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


@dataclass(kw_only=True)
class PortTypeEchoAllElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAllElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_all_element: EchoAllElement = field(
            metadata={
                "name": "echoAllElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAllElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAllElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_all_element: EchoAllElement | None = field(
            default=None,
            metadata={
                "name": "echoAllElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAllElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAnyAttributeLaxInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyAttributeLaxInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_attribute_lax: EchoAnyAttributeLax = field(
            metadata={
                "name": "echoAnyAttributeLax",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAnyAttributeLaxOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyAttributeLaxOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_attribute_lax: EchoAnyAttributeLax | None = field(
            default=None,
            metadata={
                "name": "echoAnyAttributeLax",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAnyAttributeLaxOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAnyAttributeOtherLaxInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyAttributeOtherLaxInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_attribute_other_lax: EchoAnyAttributeOtherLax = field(
            metadata={
                "name": "echoAnyAttributeOtherLax",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAnyAttributeOtherLaxOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyAttributeOtherLaxOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_attribute_other_lax: EchoAnyAttributeOtherLax | None = field(
            default=None,
            metadata={
                "name": "echoAnyAttributeOtherLax",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAnyAttributeOtherLaxOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAnyAttributeOtherSkipInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyAttributeOtherSkipInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_attribute_other_skip: EchoAnyAttributeOtherSkip = field(
            metadata={
                "name": "echoAnyAttributeOtherSkip",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAnyAttributeOtherSkipOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyAttributeOtherSkipOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_attribute_other_skip: EchoAnyAttributeOtherSkip | None = (
            field(
                default=None,
                metadata={
                    "name": "echoAnyAttributeOtherSkip",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoAnyAttributeOtherSkipOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAnyAttributeOtherStrictInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyAttributeOtherStrictInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_attribute_other_strict: EchoAnyAttributeOtherStrict = field(
            metadata={
                "name": "echoAnyAttributeOtherStrict",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAnyAttributeOtherStrictOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyAttributeOtherStrictOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_attribute_other_strict: EchoAnyAttributeOtherStrict | None = (
            field(
                default=None,
                metadata={
                    "name": "echoAnyAttributeOtherStrict",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoAnyAttributeOtherStrictOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAnyAttributeSkipInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyAttributeSkipInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_attribute_skip: EchoAnyAttributeSkip = field(
            metadata={
                "name": "echoAnyAttributeSkip",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAnyAttributeSkipOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyAttributeSkipOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_attribute_skip: EchoAnyAttributeSkip | None = field(
            default=None,
            metadata={
                "name": "echoAnyAttributeSkip",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAnyAttributeSkipOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAnyAttributeStrictInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyAttributeStrictInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_attribute_strict: EchoAnyAttributeStrict = field(
            metadata={
                "name": "echoAnyAttributeStrict",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAnyAttributeStrictOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyAttributeStrictOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_attribute_strict: EchoAnyAttributeStrict | None = field(
            default=None,
            metadata={
                "name": "echoAnyAttributeStrict",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAnyAttributeStrictOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAnySimpleTypeAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnySimpleTypeAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_simple_type_attribute: EchoAnySimpleTypeAttribute = field(
            metadata={
                "name": "echoAnySimpleTypeAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAnySimpleTypeAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnySimpleTypeAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_simple_type_attribute: EchoAnySimpleTypeAttribute | None = (
            field(
                default=None,
                metadata={
                    "name": "echoAnySimpleTypeAttribute",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoAnySimpleTypeAttributeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoAnySimpleTypeElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAnySimpleTypeElement"
    input = PortTypeEchoAnySimpleTypeElementInput
    output = PortTypeEchoAnySimpleTypeElementOutput


class PortTypeEchoAnyTypeElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAnyTypeElement"
    input = PortTypeEchoAnyTypeElementInput
    output = PortTypeEchoAnyTypeElementOutput


@dataclass(kw_only=True)
class PortTypeEchoAnyUriattributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyUriattributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_uriattribute: EchoAnyUriattribute = field(
            metadata={
                "name": "echoAnyURIAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAnyUriattributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAnyUriattributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_any_uriattribute: EchoAnyUriattribute | None = field(
            default=None,
            metadata={
                "name": "echoAnyURIAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAnyUriattributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoAnyUrielement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAnyURIElement"
    input = PortTypeEchoAnyUrielementInput
    output = PortTypeEchoAnyUrielementOutput


class PortTypeEchoAppinfoElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAppinfoElement"
    input = PortTypeEchoAppinfoElementInput
    output = PortTypeEchoAppinfoElementOutput


@dataclass(kw_only=True)
class PortTypeEchoAttributeDefaultInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeDefaultInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_default: EchoAttributeDefault = field(
            metadata={
                "name": "echoAttributeDefault",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAttributeDefaultOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeDefaultOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_default: EchoAttributeDefault | None = field(
            default=None,
            metadata={
                "name": "echoAttributeDefault",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAttributeDefaultOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAttributeElementNameClashInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeElementNameClashInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_element_name_clash: EchoAttributeElementNameClash = field(
            metadata={
                "name": "echoAttributeElementNameClash",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAttributeElementNameClashOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeElementNameClashOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_element_name_clash: (
            EchoAttributeElementNameClash | None
        ) = field(
            default=None,
            metadata={
                "name": "echoAttributeElementNameClash",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoAttributeElementNameClashOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAttributeFixedInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeFixedInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_fixed: EchoAttributeFixed = field(
            metadata={
                "name": "echoAttributeFixed",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAttributeFixedOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeFixedOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_fixed: EchoAttributeFixed | None = field(
            default=None,
            metadata={
                "name": "echoAttributeFixed",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAttributeFixedOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAttributeFormQualifiedInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeFormQualifiedInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_form_qualified: EchoAttributeFormQualified = field(
            metadata={
                "name": "echoAttributeFormQualified",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAttributeFormQualifiedOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeFormQualifiedOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_form_qualified: EchoAttributeFormQualified | None = (
            field(
                default=None,
                metadata={
                    "name": "echoAttributeFormQualified",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoAttributeFormQualifiedOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAttributeFormUnqualifiedInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeFormUnqualifiedInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_form_unqualified: EchoAttributeFormUnqualified = field(
            metadata={
                "name": "echoAttributeFormUnqualified",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAttributeFormUnqualifiedOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeFormUnqualifiedOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_form_unqualified: (
            EchoAttributeFormUnqualified | None
        ) = field(
            default=None,
            metadata={
                "name": "echoAttributeFormUnqualified",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAttributeFormUnqualifiedOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAttributeGroupInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeGroupInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_group: EchoAttributeGroup = field(
            metadata={
                "name": "echoAttributeGroup",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAttributeGroupOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeGroupOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_group: EchoAttributeGroup | None = field(
            default=None,
            metadata={
                "name": "echoAttributeGroup",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAttributeGroupOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAttributeOptionalInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeOptionalInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_optional: EchoAttributeOptional = field(
            metadata={
                "name": "echoAttributeOptional",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAttributeOptionalOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeOptionalOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_optional: EchoAttributeOptional | None = field(
            default=None,
            metadata={
                "name": "echoAttributeOptional",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAttributeOptionalOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAttributeReferenceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeReferenceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_reference: EchoAttributeReference = field(
            metadata={
                "name": "echoAttributeReference",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAttributeReferenceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeReferenceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_reference: EchoAttributeReference | None = field(
            default=None,
            metadata={
                "name": "echoAttributeReference",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAttributeReferenceOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAttributeRequiredInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeRequiredInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_required: EchoAttributeRequired = field(
            metadata={
                "name": "echoAttributeRequired",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAttributeRequiredOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeRequiredOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_required: EchoAttributeRequired | None = field(
            default=None,
            metadata={
                "name": "echoAttributeRequired",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoAttributeRequiredOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoAttributeTypeReferenceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeTypeReferenceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_type_reference: EchoAttributeTypeReference = field(
            metadata={
                "name": "echoAttributeTypeReference",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoAttributeTypeReferenceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoAttributeTypeReferenceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_attribute_type_reference: EchoAttributeTypeReference | None = (
            field(
                default=None,
                metadata={
                    "name": "echoAttributeTypeReference",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoAttributeTypeReferenceOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoBareVectorInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoBareVectorInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_bare_vector: EchoBareVector = field(
            metadata={
                "name": "echoBareVector",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoBareVectorOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoBareVectorOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_bare_vector: EchoBareVector | None = field(
            default=None,
            metadata={
                "name": "echoBareVector",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoBareVectorOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoBase64BinaryAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoBase64BinaryAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_base64_binary_attribute: EchoBase64BinaryAttribute = field(
            metadata={
                "name": "echoBase64BinaryAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoBase64BinaryAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoBase64BinaryAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_base64_binary_attribute: EchoBase64BinaryAttribute | None = field(
            default=None,
            metadata={
                "name": "echoBase64BinaryAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoBase64BinaryAttributeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoBase64BinaryElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoBase64BinaryElement"
    input = PortTypeEchoBase64BinaryElementInput
    output = PortTypeEchoBase64BinaryElementOutput


@dataclass(kw_only=True)
class PortTypeEchoBooleanAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoBooleanAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_boolean_attribute: EchoBooleanAttribute = field(
            metadata={
                "name": "echoBooleanAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoBooleanAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoBooleanAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_boolean_attribute: EchoBooleanAttribute | None = field(
            default=None,
            metadata={
                "name": "echoBooleanAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoBooleanAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoBooleanElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoBooleanElement"
    input = PortTypeEchoBooleanElementInput
    output = PortTypeEchoBooleanElementOutput


@dataclass(kw_only=True)
class PortTypeEchoByteAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoByteAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_byte_attribute: EchoByteAttribute = field(
            metadata={
                "name": "echoByteAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoByteAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoByteAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_byte_attribute: EchoByteAttribute | None = field(
            default=None,
            metadata={
                "name": "echoByteAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoByteAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoByteElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoByteElement"
    )
    input = PortTypeEchoByteElementInput
    output = PortTypeEchoByteElementOutput


class PortTypeEchoByteSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoByteSimpleTypePattern"
    input = PortTypeEchoByteSimpleTypePatternInput
    output = PortTypeEchoByteSimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoChoiceChoiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoChoiceChoiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_choice_choice: EchoChoiceChoice = field(
            metadata={
                "name": "echoChoiceChoice",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoChoiceChoiceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoChoiceChoiceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_choice_choice: EchoChoiceChoice | None = field(
            default=None,
            metadata={
                "name": "echoChoiceChoice",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoChoiceChoiceOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoChoiceElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoChoiceElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_choice_element: EchoChoiceElement = field(
            metadata={
                "name": "echoChoiceElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoChoiceElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoChoiceElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_choice_element: EchoChoiceElement | None = field(
            default=None,
            metadata={
                "name": "echoChoiceElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoChoiceElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoChoiceMaxOccursFiniteInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoChoiceMaxOccursFiniteInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_choice_max_occurs_finite: EchoChoiceMaxOccursFinite = field(
            metadata={
                "name": "echoChoiceMaxOccursFinite",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoChoiceMaxOccursFiniteOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoChoiceMaxOccursFiniteOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_choice_max_occurs_finite: EchoChoiceMaxOccursFinite | None = (
            field(
                default=None,
                metadata={
                    "name": "echoChoiceMaxOccursFinite",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoChoiceMaxOccursFiniteOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoChoiceMaxOccursUnboundedInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoChoiceMaxOccursUnboundedInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_choice_max_occurs_unbounded: EchoChoiceMaxOccursUnbounded = field(
            metadata={
                "name": "echoChoiceMaxOccursUnbounded",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoChoiceMaxOccursUnboundedOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoChoiceMaxOccursUnboundedOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_choice_max_occurs_unbounded: (
            EchoChoiceMaxOccursUnbounded | None
        ) = field(
            default=None,
            metadata={
                "name": "echoChoiceMaxOccursUnbounded",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoChoiceMaxOccursUnboundedOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoChoiceMinOccurs0Input:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoChoiceMinOccurs0Input.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_choice_min_occurs0: EchoChoiceMinOccurs0 = field(
            metadata={
                "name": "echoChoiceMinOccurs0",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoChoiceMinOccurs0Output:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoChoiceMinOccurs0Output.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_choice_min_occurs0: EchoChoiceMinOccurs0 | None = field(
            default=None,
            metadata={
                "name": "echoChoiceMinOccurs0",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoChoiceMinOccurs0Output.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoChoiceMinOccursFiniteInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoChoiceMinOccursFiniteInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_choice_min_occurs_finite: EchoChoiceMinOccursFinite = field(
            metadata={
                "name": "echoChoiceMinOccursFinite",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoChoiceMinOccursFiniteOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoChoiceMinOccursFiniteOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_choice_min_occurs_finite: EchoChoiceMinOccursFinite | None = (
            field(
                default=None,
                metadata={
                    "name": "echoChoiceMinOccursFinite",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoChoiceMinOccursFiniteOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoChoiceSequenceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoChoiceSequenceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_choice_sequence: EchoChoiceSequence = field(
            metadata={
                "name": "echoChoiceSequence",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoChoiceSequenceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoChoiceSequenceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_choice_sequence: EchoChoiceSequence | None = field(
            default=None,
            metadata={
                "name": "echoChoiceSequence",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoChoiceSequenceOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeAllInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeAllInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_all: EchoComplexTypeAll = field(
            metadata={
                "name": "echoComplexTypeAll",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeAllOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeAllOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_all: EchoComplexTypeAll | None = field(
            default=None,
            metadata={
                "name": "echoComplexTypeAll",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoComplexTypeAllOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeAnyAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeAnyAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_any_attribute: EchoComplexTypeAnyAttribute = field(
            metadata={
                "name": "echoComplexTypeAnyAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeAnyAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeAnyAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_any_attribute: EchoComplexTypeAnyAttribute | None = (
            field(
                default=None,
                metadata={
                    "name": "echoComplexTypeAnyAttribute",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoComplexTypeAnyAttributeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_attribute: EchoComplexTypeAttribute = field(
            metadata={
                "name": "echoComplexTypeAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_attribute: EchoComplexTypeAttribute | None = field(
            default=None,
            metadata={
                "name": "echoComplexTypeAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoComplexTypeAttributeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeChoiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeChoiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_choice: EchoComplexTypeChoice = field(
            metadata={
                "name": "echoComplexTypeChoice",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeChoiceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeChoiceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_choice: EchoComplexTypeChoice | None = field(
            default=None,
            metadata={
                "name": "echoComplexTypeChoice",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoComplexTypeChoiceOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeConcreteInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeConcreteInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_concrete: EchoComplexTypeConcrete = field(
            metadata={
                "name": "echoComplexTypeConcrete",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeConcreteOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeConcreteOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_concrete: EchoComplexTypeConcrete | None = field(
            default=None,
            metadata={
                "name": "echoComplexTypeConcrete",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoComplexTypeConcreteOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeOnlyAttributeGroupInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeOnlyAttributeGroupInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_only_attribute_group: EchoComplexTypeOnlyAttributeGroup = field(
            metadata={
                "name": "echoComplexTypeOnlyAttributeGroup",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeOnlyAttributeGroupOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeOnlyAttributeGroupOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_only_attribute_group: (
            EchoComplexTypeOnlyAttributeGroup | None
        ) = field(
            default=None,
            metadata={
                "name": "echoComplexTypeOnlyAttributeGroup",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoComplexTypeOnlyAttributeGroupOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeOnlyAttributesInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeOnlyAttributesInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_only_attributes: EchoComplexTypeOnlyAttributes = field(
            metadata={
                "name": "echoComplexTypeOnlyAttributes",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeOnlyAttributesOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeOnlyAttributesOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_only_attributes: (
            EchoComplexTypeOnlyAttributes | None
        ) = field(
            default=None,
            metadata={
                "name": "echoComplexTypeOnlyAttributes",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoComplexTypeOnlyAttributesOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeSequenceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeSequenceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_sequence: EchoComplexTypeSequence = field(
            metadata={
                "name": "echoComplexTypeSequence",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeSequenceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeSequenceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_sequence: EchoComplexTypeSequence | None = field(
            default=None,
            metadata={
                "name": "echoComplexTypeSequence",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoComplexTypeSequenceOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoDateAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDateAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_date_attribute: EchoDateAttribute = field(
            metadata={
                "name": "echoDateAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDateAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDateAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_date_attribute: EchoDateAttribute | None = field(
            default=None,
            metadata={
                "name": "echoDateAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoDateAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoDateElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDateElement"
    )
    input = PortTypeEchoDateElementInput
    output = PortTypeEchoDateElementOutput


class PortTypeEchoDateSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDateSimpleTypePattern"
    input = PortTypeEchoDateSimpleTypePatternInput
    output = PortTypeEchoDateSimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoDateTimeAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDateTimeAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_date_time_attribute: EchoDateTimeAttribute = field(
            metadata={
                "name": "echoDateTimeAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDateTimeAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDateTimeAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_date_time_attribute: EchoDateTimeAttribute | None = field(
            default=None,
            metadata={
                "name": "echoDateTimeAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoDateTimeAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoDateTimeElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDateTimeElement"
    input = PortTypeEchoDateTimeElementInput
    output = PortTypeEchoDateTimeElementOutput


@dataclass(kw_only=True)
class PortTypeEchoDecimalAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDecimalAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_decimal_attribute: EchoDecimalAttribute = field(
            metadata={
                "name": "echoDecimalAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDecimalAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDecimalAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_decimal_attribute: EchoDecimalAttribute | None = field(
            default=None,
            metadata={
                "name": "echoDecimalAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoDecimalAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoDecimalElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDecimalElement"
    input = PortTypeEchoDecimalElementInput
    output = PortTypeEchoDecimalElementOutput


@dataclass(kw_only=True)
class PortTypeEchoDecimalEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDecimalEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_decimal_enumeration_type: EchoDecimalEnumerationType = field(
            metadata={
                "name": "echoDecimalEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDecimalEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDecimalEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_decimal_enumeration_type: EchoDecimalEnumerationType | None = (
            field(
                default=None,
                metadata={
                    "name": "echoDecimalEnumerationType",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoDecimalEnumerationTypeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoDecimalSimpleTypeFractionDigits:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDecimalSimpleTypeFractionDigits"
    input = PortTypeEchoDecimalSimpleTypeFractionDigitsInput
    output = PortTypeEchoDecimalSimpleTypeFractionDigitsOutput


class PortTypeEchoDecimalSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDecimalSimpleTypePattern"
    input = PortTypeEchoDecimalSimpleTypePatternInput
    output = PortTypeEchoDecimalSimpleTypePatternOutput


class PortTypeEchoDecimalSimpleTypeTotalDigits:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDecimalSimpleTypeTotalDigits"
    input = PortTypeEchoDecimalSimpleTypeTotalDigitsInput
    output = PortTypeEchoDecimalSimpleTypeTotalDigitsOutput


class PortTypeEchoDocumentationElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDocumentationElement"
    input = PortTypeEchoDocumentationElementInput
    output = PortTypeEchoDocumentationElementOutput


@dataclass(kw_only=True)
class PortTypeEchoDoubleAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDoubleAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_double_attribute: EchoDoubleAttribute = field(
            metadata={
                "name": "echoDoubleAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDoubleAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDoubleAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_double_attribute: EchoDoubleAttribute | None = field(
            default=None,
            metadata={
                "name": "echoDoubleAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoDoubleAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoDoubleElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDoubleElement"
    input = PortTypeEchoDoubleElementInput
    output = PortTypeEchoDoubleElementOutput


@dataclass(kw_only=True)
class PortTypeEchoDoubleEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDoubleEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_double_enumeration_type: EchoDoubleEnumerationType = field(
            metadata={
                "name": "echoDoubleEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDoubleEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDoubleEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_double_enumeration_type: EchoDoubleEnumerationType | None = field(
            default=None,
            metadata={
                "name": "echoDoubleEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoDoubleEnumerationTypeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoDoubleSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDoubleSimpleTypePattern"
    input = PortTypeEchoDoubleSimpleTypePatternInput
    output = PortTypeEchoDoubleSimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoDurationAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDurationAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_duration_attribute: EchoDurationAttribute = field(
            metadata={
                "name": "echoDurationAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoDurationAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoDurationAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_duration_attribute: EchoDurationAttribute | None = field(
            default=None,
            metadata={
                "name": "echoDurationAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoDurationAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoDurationElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDurationElement"
    input = PortTypeEchoDurationElementInput
    output = PortTypeEchoDurationElementOutput


class PortTypeEchoEntitiesattribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoENTITIESAttribute"
    input = PortTypeEchoEntitiesattributeInput
    output = PortTypeEchoEntitiesattributeOutput


class PortTypeEchoEntitieselement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoENTITIESElement"
    input = PortTypeEchoEntitieselementInput
    output = PortTypeEchoEntitieselementOutput


class PortTypeEchoEntityattribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoENTITYAttribute"
    input = PortTypeEchoEntityattributeInput
    output = PortTypeEchoEntityattributeOutput


class PortTypeEchoEntityelement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoENTITYElement"
    input = PortTypeEchoEntityelementInput
    output = PortTypeEchoEntityelementOutput


@dataclass(kw_only=True)
class PortTypeEchoElementDefaultInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementDefaultInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_default: EchoElementDefault = field(
            metadata={
                "name": "echoElementDefault",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementDefaultOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementDefaultOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_default: EchoElementDefault | None = field(
            default=None,
            metadata={
                "name": "echoElementDefault",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoElementDefaultOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoElementEmptyComplexType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementEmptyComplexType"
    input = PortTypeEchoElementEmptyComplexTypeInput
    output = PortTypeEchoElementEmptyComplexTypeOutput


class PortTypeEchoElementEmptySequence:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementEmptySequence"
    input = PortTypeEchoElementEmptySequenceInput
    output = PortTypeEchoElementEmptySequenceOutput


class PortTypeEchoElementFixed:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementFixed"
    )
    input = PortTypeEchoElementFixedInput
    output = PortTypeEchoElementFixedOutput


@dataclass(kw_only=True)
class PortTypeEchoElementFormQualifiedInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementFormQualifiedInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_form_qualified: EchoElementFormQualified = field(
            metadata={
                "name": "echoElementFormQualified",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementFormQualifiedOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementFormQualifiedOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_form_qualified: EchoElementFormQualified | None = field(
            default=None,
            metadata={
                "name": "echoElementFormQualified",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoElementFormQualifiedOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementFormUnqualifiedInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementFormUnqualifiedInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_form_unqualified: EchoElementFormUnqualified = field(
            metadata={
                "name": "echoElementFormUnqualified",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementFormUnqualifiedOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementFormUnqualifiedOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_form_unqualified: EchoElementFormUnqualified | None = (
            field(
                default=None,
                metadata={
                    "name": "echoElementFormUnqualified",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoElementFormUnqualifiedOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementGroupInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementGroupInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_group: EchoElementGroup = field(
            metadata={
                "name": "echoElementGroup",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementGroupOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementGroupOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_group: EchoElementGroup | None = field(
            default=None,
            metadata={
                "name": "echoElementGroup",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoElementGroupOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementMaxOccurs1Input:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMaxOccurs1Input.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_max_occurs1: EchoElementMaxOccurs1 = field(
            metadata={
                "name": "echoElementMaxOccurs1",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementMaxOccurs1Output:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMaxOccurs1Output.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_max_occurs1: EchoElementMaxOccurs1 | None = field(
            default=None,
            metadata={
                "name": "echoElementMaxOccurs1",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoElementMaxOccurs1Output.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementMaxOccursFiniteInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMaxOccursFiniteInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_max_occurs_finite: EchoElementMaxOccursFinite = field(
            metadata={
                "name": "echoElementMaxOccursFinite",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementMaxOccursFiniteOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMaxOccursFiniteOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_max_occurs_finite: EchoElementMaxOccursFinite | None = (
            field(
                default=None,
                metadata={
                    "name": "echoElementMaxOccursFinite",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoElementMaxOccursFiniteOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementMaxOccursUnboundedInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMaxOccursUnboundedInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_max_occurs_unbounded: EchoElementMaxOccursUnbounded = field(
            metadata={
                "name": "echoElementMaxOccursUnbounded",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementMaxOccursUnboundedOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMaxOccursUnboundedOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_max_occurs_unbounded: (
            EchoElementMaxOccursUnbounded | None
        ) = field(
            default=None,
            metadata={
                "name": "echoElementMaxOccursUnbounded",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoElementMaxOccursUnboundedOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccurs0MaxOccursFiniteInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccurs0MaxOccursFiniteInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs0_max_occurs_finite: EchoElementMinOccurs0MaxOccursFinite = field(
            metadata={
                "name": "echoElementMinOccurs0MaxOccursFinite",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccurs0MaxOccursFiniteOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccurs0MaxOccursFiniteOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs0_max_occurs_finite: (
            EchoElementMinOccurs0MaxOccursFinite | None
        ) = field(
            default=None,
            metadata={
                "name": "echoElementMinOccurs0MaxOccursFinite",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoElementMinOccurs0MaxOccursFiniteOutput.Body.Fault
            | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccurs0MaxOccursUnboundedInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccurs0MaxOccursUnboundedInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs0_max_occurs_unbounded: EchoElementMinOccurs0MaxOccursUnbounded = field(
            metadata={
                "name": "echoElementMinOccurs0MaxOccursUnbounded",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccurs0MaxOccursUnboundedOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccurs0MaxOccursUnboundedOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs0_max_occurs_unbounded: (
            EchoElementMinOccurs0MaxOccursUnbounded | None
        ) = field(
            default=None,
            metadata={
                "name": "echoElementMinOccurs0MaxOccursUnbounded",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoElementMinOccurs0MaxOccursUnboundedOutput.Body.Fault
            | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccurs0Input:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccurs0Input.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs0: EchoElementMinOccurs0 = field(
            metadata={
                "name": "echoElementMinOccurs0",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccurs0Output:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccurs0Output.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs0: EchoElementMinOccurs0 | None = field(
            default=None,
            metadata={
                "name": "echoElementMinOccurs0",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoElementMinOccurs0Output.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccurs1MaxOccursUnboundedInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccurs1MaxOccursUnboundedInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs1_max_occurs_unbounded: EchoElementMinOccurs1MaxOccursUnbounded = field(
            metadata={
                "name": "echoElementMinOccurs1MaxOccursUnbounded",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccurs1MaxOccursUnboundedOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccurs1MaxOccursUnboundedOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs1_max_occurs_unbounded: (
            EchoElementMinOccurs1MaxOccursUnbounded | None
        ) = field(
            default=None,
            metadata={
                "name": "echoElementMinOccurs1MaxOccursUnbounded",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoElementMinOccurs1MaxOccursUnboundedOutput.Body.Fault
            | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccurs1Input:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccurs1Input.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs1: EchoElementMinOccurs1 = field(
            metadata={
                "name": "echoElementMinOccurs1",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccurs1Output:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccurs1Output.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs1: EchoElementMinOccurs1 | None = field(
            default=None,
            metadata={
                "name": "echoElementMinOccurs1",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoElementMinOccurs1Output.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccurs2MaxOccurs2Input:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccurs2MaxOccurs2Input.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs2_max_occurs2: EchoElementMinOccurs2MaxOccurs2 = field(
            metadata={
                "name": "echoElementMinOccurs2MaxOccurs2",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccurs2MaxOccurs2Output:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccurs2MaxOccurs2Output.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs2_max_occurs2: (
            EchoElementMinOccurs2MaxOccurs2 | None
        ) = field(
            default=None,
            metadata={
                "name": "echoElementMinOccurs2MaxOccurs2",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoElementMinOccurs2MaxOccurs2Output.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccurs2OrMoreInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccurs2OrMoreInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs2or_more: EchoElementMinOccurs2OrMore = field(
            metadata={
                "name": "echoElementMinOccurs2orMore",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccurs2OrMoreOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccurs2OrMoreOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs2or_more: EchoElementMinOccurs2OrMore | None = (
            field(
                default=None,
                metadata={
                    "name": "echoElementMinOccurs2orMore",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoElementMinOccurs2OrMoreOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccursFiniteInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccursFiniteInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs_finite: EchoElementMinOccursFinite = field(
            metadata={
                "name": "echoElementMinOccursFinite",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementMinOccursFiniteOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementMinOccursFiniteOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_min_occurs_finite: EchoElementMinOccursFinite | None = (
            field(
                default=None,
                metadata={
                    "name": "echoElementMinOccursFinite",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoElementMinOccursFiniteOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoElementTypeDefaultNamespace:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementTypeDefaultNamespace"
    input = PortTypeEchoElementTypeDefaultNamespaceInput
    output = PortTypeEchoElementTypeDefaultNamespaceOutput


@dataclass(kw_only=True)
class PortTypeEchoExtendedSimpleContentInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSimpleContentInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_simple_content: EchoExtendedSimpleContent = field(
            metadata={
                "name": "echoExtendedSimpleContent",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSimpleContentOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSimpleContentOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_simple_content: EchoExtendedSimpleContent | None = field(
            default=None,
            metadata={
                "name": "echoExtendedSimpleContent",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoExtendedSimpleContentOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSimpleTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSimpleTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_simple_type: EchoExtendedSimpleType = field(
            metadata={
                "name": "echoExtendedSimpleType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSimpleTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSimpleTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_simple_type: EchoExtendedSimpleType | None = field(
            default=None,
            metadata={
                "name": "echoExtendedSimpleType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoExtendedSimpleTypeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoFloatAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoFloatAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_float_attribute: EchoFloatAttribute = field(
            metadata={
                "name": "echoFloatAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoFloatAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoFloatAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_float_attribute: EchoFloatAttribute | None = field(
            default=None,
            metadata={
                "name": "echoFloatAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoFloatAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoFloatElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoFloatElement"
    )
    input = PortTypeEchoFloatElementInput
    output = PortTypeEchoFloatElementOutput


@dataclass(kw_only=True)
class PortTypeEchoFloatEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoFloatEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_float_enumeration_type: EchoFloatEnumerationType = field(
            metadata={
                "name": "echoFloatEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoFloatEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoFloatEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_float_enumeration_type: EchoFloatEnumerationType | None = field(
            default=None,
            metadata={
                "name": "echoFloatEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoFloatEnumerationTypeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoFloatSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoFloatSimpleTypePattern"
    input = PortTypeEchoFloatSimpleTypePatternInput
    output = PortTypeEchoFloatSimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoGdayAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGdayAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gday_attribute: EchoGdayAttribute = field(
            metadata={
                "name": "echoGDayAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGdayAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGdayAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gday_attribute: EchoGdayAttribute | None = field(
            default=None,
            metadata={
                "name": "echoGDayAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGdayAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoGdayElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGDayElement"
    )
    input = PortTypeEchoGdayElementInput
    output = PortTypeEchoGdayElementOutput


class PortTypeEchoGdaySimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGDaySimpleTypePattern"
    input = PortTypeEchoGdaySimpleTypePatternInput
    output = PortTypeEchoGdaySimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoGmonthAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGmonthAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gmonth_attribute: EchoGmonthAttribute = field(
            metadata={
                "name": "echoGMonthAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGmonthAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGmonthAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gmonth_attribute: EchoGmonthAttribute | None = field(
            default=None,
            metadata={
                "name": "echoGMonthAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGmonthAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGmonthDayAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGmonthDayAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gmonth_day_attribute: EchoGmonthDayAttribute = field(
            metadata={
                "name": "echoGMonthDayAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGmonthDayAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGmonthDayAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gmonth_day_attribute: EchoGmonthDayAttribute | None = field(
            default=None,
            metadata={
                "name": "echoGMonthDayAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGmonthDayAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoGmonthDayElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGMonthDayElement"
    input = PortTypeEchoGmonthDayElementInput
    output = PortTypeEchoGmonthDayElementOutput


class PortTypeEchoGmonthDaySimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGMonthDaySimpleTypePattern"
    input = PortTypeEchoGmonthDaySimpleTypePatternInput
    output = PortTypeEchoGmonthDaySimpleTypePatternOutput


class PortTypeEchoGmonthElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGMonthElement"
    input = PortTypeEchoGmonthElementInput
    output = PortTypeEchoGmonthElementOutput


class PortTypeEchoGmonthSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGMonthSimpleTypePattern"
    input = PortTypeEchoGmonthSimpleTypePatternInput
    output = PortTypeEchoGmonthSimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoGyearAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGyearAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gyear_attribute: EchoGyearAttribute = field(
            metadata={
                "name": "echoGYearAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGyearAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGyearAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gyear_attribute: EchoGyearAttribute | None = field(
            default=None,
            metadata={
                "name": "echoGYearAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGyearAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoGyearElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGYearElement"
    )
    input = PortTypeEchoGyearElementInput
    output = PortTypeEchoGyearElementOutput


@dataclass(kw_only=True)
class PortTypeEchoGyearMonthAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGyearMonthAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gyear_month_attribute: EchoGyearMonthAttribute = field(
            metadata={
                "name": "echoGYearMonthAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGyearMonthAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGyearMonthAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_gyear_month_attribute: EchoGyearMonthAttribute | None = field(
            default=None,
            metadata={
                "name": "echoGYearMonthAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGyearMonthAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoGyearMonthElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGYearMonthElement"
    input = PortTypeEchoGyearMonthElementInput
    output = PortTypeEchoGyearMonthElementOutput


class PortTypeEchoGyearMonthSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGYearMonthSimpleTypePattern"
    input = PortTypeEchoGyearMonthSimpleTypePatternInput
    output = PortTypeEchoGyearMonthSimpleTypePatternOutput


class PortTypeEchoGyearSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGYearSimpleTypePattern"
    input = PortTypeEchoGyearSimpleTypePatternInput
    output = PortTypeEchoGyearSimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoGlobalAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_attribute: EchoGlobalAttribute = field(
            metadata={
                "name": "echoGlobalAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_attribute: EchoGlobalAttribute | None = field(
            default=None,
            metadata={
                "name": "echoGlobalAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGlobalAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGlobalComplexTypeBlockInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalComplexTypeBlockInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_complex_type_block: EchoGlobalComplexTypeBlock = field(
            metadata={
                "name": "echoGlobalComplexTypeBlock",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalComplexTypeBlockOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalComplexTypeBlockOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_complex_type_block: EchoGlobalComplexTypeBlock | None = (
            field(
                default=None,
                metadata={
                    "name": "echoGlobalComplexTypeBlock",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoGlobalComplexTypeBlockOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGlobalComplexTypeEmptyExtensionInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalComplexTypeEmptyExtensionInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_complex_type_empty_extension: EchoGlobalComplexTypeEmptyExtension = field(
            metadata={
                "name": "echoGlobalComplexTypeEmptyExtension",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalComplexTypeEmptyExtensionOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalComplexTypeEmptyExtensionOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_complex_type_empty_extension: (
            EchoGlobalComplexTypeEmptyExtension | None
        ) = field(
            default=None,
            metadata={
                "name": "echoGlobalComplexTypeEmptyExtension",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoGlobalComplexTypeEmptyExtensionOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGlobalComplexTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalComplexTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_complex_type: EchoGlobalComplexType = field(
            metadata={
                "name": "echoGlobalComplexType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalComplexTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalComplexTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_complex_type: EchoGlobalComplexType | None = field(
            default=None,
            metadata={
                "name": "echoGlobalComplexType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGlobalComplexTypeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoGlobalElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalElement"
    input = PortTypeEchoGlobalElementInput
    output = PortTypeEchoGlobalElementOutput


class PortTypeEchoGlobalElementAll:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalElementAll"
    input = PortTypeEchoGlobalElementAllInput
    output = PortTypeEchoGlobalElementAllOutput


class PortTypeEchoGlobalElementBlock:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalElementBlock"
    input = PortTypeEchoGlobalElementBlockInput
    output = PortTypeEchoGlobalElementBlockOutput


class PortTypeEchoGlobalElementChoice:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalElementChoice"
    input = PortTypeEchoGlobalElementChoiceInput
    output = PortTypeEchoGlobalElementChoiceOutput


class PortTypeEchoGlobalElementComplexTypeEmptyExtension:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalElementComplexTypeEmptyExtension"
    input = PortTypeEchoGlobalElementComplexTypeEmptyExtensionInput
    output = PortTypeEchoGlobalElementComplexTypeEmptyExtensionOutput


class PortTypeEchoGlobalElementComplexTypeSequenceExtension:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalElementComplexTypeSequenceExtension"
    input = PortTypeEchoGlobalElementComplexTypeSequenceExtensionInput
    output = PortTypeEchoGlobalElementComplexTypeSequenceExtensionOutput


class PortTypeEchoGlobalElementConcrete:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalElementConcrete"
    input = PortTypeEchoGlobalElementConcreteInput
    output = PortTypeEchoGlobalElementConcreteOutput


class PortTypeEchoGlobalElementDefault:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalElementDefault"
    input = PortTypeEchoGlobalElementDefaultInput
    output = PortTypeEchoGlobalElementDefaultOutput


class PortTypeEchoGlobalElementFinal:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalElementFinal"
    input = PortTypeEchoGlobalElementFinalInput
    output = PortTypeEchoGlobalElementFinalOutput


class PortTypeEchoGlobalElementSequence:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalElementSequence"
    input = PortTypeEchoGlobalElementSequenceInput
    output = PortTypeEchoGlobalElementSequenceOutput


class PortTypeEchoGlobalElementSequenceAny:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalElementSequenceAny"
    input = PortTypeEchoGlobalElementSequenceAnyInput
    output = PortTypeEchoGlobalElementSequenceAnyOutput


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementSimpleTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementSimpleTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_simple_type: EchoGlobalElementSimpleType = field(
            metadata={
                "name": "echoGlobalElementSimpleType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementSimpleTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementSimpleTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_simple_type: EchoGlobalElementSimpleType | None = (
            field(
                default=None,
                metadata={
                    "name": "echoGlobalElementSimpleType",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoGlobalElementSimpleTypeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoGlobalSimpleTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalSimpleTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_simple_type: EchoGlobalSimpleType = field(
            metadata={
                "name": "echoGlobalSimpleType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalSimpleTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalSimpleTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_simple_type: EchoGlobalSimpleType | None = field(
            default=None,
            metadata={
                "name": "echoGlobalSimpleType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGlobalSimpleTypeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoHexBinaryAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoHexBinaryAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_hex_binary_attribute: EchoHexBinaryAttribute = field(
            metadata={
                "name": "echoHexBinaryAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoHexBinaryAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoHexBinaryAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_hex_binary_attribute: EchoHexBinaryAttribute | None = field(
            default=None,
            metadata={
                "name": "echoHexBinaryAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoHexBinaryAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoHexBinaryElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoHexBinaryElement"
    input = PortTypeEchoHexBinaryElementInput
    output = PortTypeEchoHexBinaryElementOutput


class PortTypeEchoIdattribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoIDAttribute"
    )
    input = PortTypeEchoIdattributeInput
    output = PortTypeEchoIdattributeOutput


class PortTypeEchoIdelement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoIDElement"
    )
    input = PortTypeEchoIdelementInput
    output = PortTypeEchoIdelementOutput


class PortTypeEchoIdrefattribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoIDREFAttribute"
    input = PortTypeEchoIdrefattributeInput
    output = PortTypeEchoIdrefattributeOutput


class PortTypeEchoIdrefelement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoIDREFElement"
    )
    input = PortTypeEchoIdrefelementInput
    output = PortTypeEchoIdrefelementOutput


class PortTypeEchoIdrefsattribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoIDREFSAttribute"
    input = PortTypeEchoIdrefsattributeInput
    output = PortTypeEchoIdrefsattributeOutput


class PortTypeEchoIdrefselement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoIDREFSElement"
    input = PortTypeEchoIdrefselementInput
    output = PortTypeEchoIdrefselementOutput


@dataclass(kw_only=True)
class PortTypeEchoIdInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_id: EchoId = field(
            metadata={
                "name": "echoId",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIdOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIdOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_id: EchoId | None = field(
            default=None,
            metadata={
                "name": "echoId",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoIdOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoIdentifierName:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoIdentifierName"
    input = PortTypeEchoIdentifierNameInput
    output = PortTypeEchoIdentifierNameOutput


@dataclass(kw_only=True)
class PortTypeEchoIntAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_int_attribute: EchoIntAttribute = field(
            metadata={
                "name": "echoIntAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIntAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_int_attribute: EchoIntAttribute | None = field(
            default=None,
            metadata={
                "name": "echoIntAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoIntAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoIntElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoIntElement"
    )
    input = PortTypeEchoIntElementInput
    output = PortTypeEchoIntElementOutput


@dataclass(kw_only=True)
class PortTypeEchoIntEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_int_enumeration_type: EchoIntEnumerationType = field(
            metadata={
                "name": "echoIntEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIntEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_int_enumeration_type: EchoIntEnumerationType | None = field(
            default=None,
            metadata={
                "name": "echoIntEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoIntEnumerationTypeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoIntSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoIntSimpleTypePattern"
    input = PortTypeEchoIntSimpleTypePatternInput
    output = PortTypeEchoIntSimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoIntegerAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntegerAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_integer_attribute: EchoIntegerAttribute = field(
            metadata={
                "name": "echoIntegerAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIntegerAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntegerAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_integer_attribute: EchoIntegerAttribute | None = field(
            default=None,
            metadata={
                "name": "echoIntegerAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoIntegerAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoIntegerElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoIntegerElement"
    input = PortTypeEchoIntegerElementInput
    output = PortTypeEchoIntegerElementOutput


@dataclass(kw_only=True)
class PortTypeEchoIntegerEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntegerEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_integer_enumeration_type: EchoIntegerEnumerationType = field(
            metadata={
                "name": "echoIntegerEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoIntegerEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoIntegerEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_integer_enumeration_type: EchoIntegerEnumerationType | None = (
            field(
                default=None,
                metadata={
                    "name": "echoIntegerEnumerationType",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoIntegerEnumerationTypeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoIntegerSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoIntegerSimpleTypePattern"
    input = PortTypeEchoIntegerSimpleTypePatternInput
    output = PortTypeEchoIntegerSimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoLanguageAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLanguageAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_language_attribute: EchoLanguageAttribute = field(
            metadata={
                "name": "echoLanguageAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoLanguageAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLanguageAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_language_attribute: EchoLanguageAttribute | None = field(
            default=None,
            metadata={
                "name": "echoLanguageAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoLanguageAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoLanguageElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoLanguageElement"
    input = PortTypeEchoLanguageElementInput
    output = PortTypeEchoLanguageElementOutput


@dataclass(kw_only=True)
class PortTypeEchoLanguageEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLanguageEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_language_enumeration_type: EchoLanguageEnumerationType = field(
            metadata={
                "name": "echoLanguageEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoLanguageEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLanguageEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_language_enumeration_type: EchoLanguageEnumerationType | None = (
            field(
                default=None,
                metadata={
                    "name": "echoLanguageEnumerationType",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoLanguageEnumerationTypeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoList:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoList"
    )
    input = PortTypeEchoListInput
    output = PortTypeEchoListOutput


@dataclass(kw_only=True)
class PortTypeEchoLocalElementComplexTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLocalElementComplexTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_local_element_complex_type: EchoLocalElementComplexType = field(
            metadata={
                "name": "echoLocalElementComplexType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoLocalElementComplexTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLocalElementComplexTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_local_element_complex_type: EchoLocalElementComplexType | None = (
            field(
                default=None,
                metadata={
                    "name": "echoLocalElementComplexType",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoLocalElementComplexTypeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoLongAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLongAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_long_attribute: EchoLongAttribute = field(
            metadata={
                "name": "echoLongAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoLongAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLongAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_long_attribute: EchoLongAttribute | None = field(
            default=None,
            metadata={
                "name": "echoLongAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoLongAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoLongElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoLongElement"
    )
    input = PortTypeEchoLongElementInput
    output = PortTypeEchoLongElementOutput


@dataclass(kw_only=True)
class PortTypeEchoLongEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLongEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_long_enumeration_type: EchoLongEnumerationType = field(
            metadata={
                "name": "echoLongEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoLongEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLongEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_long_enumeration_type: EchoLongEnumerationType | None = field(
            default=None,
            metadata={
                "name": "echoLongEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoLongEnumerationTypeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoLongSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoLongSimpleTypePattern"
    input = PortTypeEchoLongSimpleTypePatternInput
    output = PortTypeEchoLongSimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoMaxOccurs1Input:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoMaxOccurs1Input.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_max_occurs1: EchoMaxOccurs1 = field(
            metadata={
                "name": "echoMaxOccurs1",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoMaxOccurs1Output:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoMaxOccurs1Output.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_max_occurs1: EchoMaxOccurs1 | None = field(
            default=None,
            metadata={
                "name": "echoMaxOccurs1",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoMaxOccurs1Output.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoMinOccurs1Input:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoMinOccurs1Input.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_min_occurs1: EchoMinOccurs1 = field(
            metadata={
                "name": "echoMinOccurs1",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoMinOccurs1Output:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoMinOccurs1Output.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_min_occurs1: EchoMinOccurs1 | None = field(
            default=None,
            metadata={
                "name": "echoMinOccurs1",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoMinOccurs1Output.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoMixedComplexContentInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoMixedComplexContentInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_mixed_complex_content: EchoMixedComplexContent = field(
            metadata={
                "name": "echoMixedComplexContent",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoMixedComplexContentOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoMixedComplexContentOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_mixed_complex_content: EchoMixedComplexContent | None = field(
            default=None,
            metadata={
                "name": "echoMixedComplexContent",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoMixedComplexContentOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoMixedContentTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoMixedContentTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_mixed_content_type: EchoMixedContentType = field(
            metadata={
                "name": "echoMixedContentType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoMixedContentTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoMixedContentTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_mixed_content_type: EchoMixedContentType | None = field(
            default=None,
            metadata={
                "name": "echoMixedContentType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoMixedContentTypeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoNcnameAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNCNameAttribute"
    input = PortTypeEchoNcnameAttributeInput
    output = PortTypeEchoNcnameAttributeOutput


class PortTypeEchoNcnameElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNCNameElement"
    input = PortTypeEchoNcnameElementInput
    output = PortTypeEchoNcnameElementOutput


class PortTypeEchoNmtokenattribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNMTOKENAttribute"
    input = PortTypeEchoNmtokenattributeInput
    output = PortTypeEchoNmtokenattributeOutput


class PortTypeEchoNmtokenelement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNMTOKENElement"
    input = PortTypeEchoNmtokenelementInput
    output = PortTypeEchoNmtokenelementOutput


@dataclass(kw_only=True)
class PortTypeEchoNmtokenenumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNmtokenenumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nmtokenenumeration_type: EchoNmtokenenumerationType = field(
            metadata={
                "name": "echoNMTOKENEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNmtokenenumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNmtokenenumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nmtokenenumeration_type: EchoNmtokenenumerationType | None = (
            field(
                default=None,
                metadata={
                    "name": "echoNMTOKENEnumerationType",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoNmtokenenumerationTypeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoNmtokensattribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNMTOKENSAttribute"
    input = PortTypeEchoNmtokensattributeInput
    output = PortTypeEchoNmtokensattributeOutput


class PortTypeEchoNmtokenselement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNMTOKENSElement"
    input = PortTypeEchoNmtokenselementInput
    output = PortTypeEchoNmtokenselementOutput


@dataclass(kw_only=True)
class PortTypeEchoNameAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNameAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_name_attribute: EchoNameAttribute = field(
            metadata={
                "name": "echoNameAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNameAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNameAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_name_attribute: EchoNameAttribute | None = field(
            default=None,
            metadata={
                "name": "echoNameAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoNameAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoNameElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNameElement"
    )
    input = PortTypeEchoNameElementInput
    output = PortTypeEchoNameElementOutput


@dataclass(kw_only=True)
class PortTypeEchoNegativeIntegerAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNegativeIntegerAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_negative_integer_attribute: EchoNegativeIntegerAttribute = field(
            metadata={
                "name": "echoNegativeIntegerAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNegativeIntegerAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNegativeIntegerAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_negative_integer_attribute: (
            EchoNegativeIntegerAttribute | None
        ) = field(
            default=None,
            metadata={
                "name": "echoNegativeIntegerAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoNegativeIntegerAttributeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoNegativeIntegerElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNegativeIntegerElement"
    input = PortTypeEchoNegativeIntegerElementInput
    output = PortTypeEchoNegativeIntegerElementOutput


@dataclass(kw_only=True)
class PortTypeEchoNillableElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNillableElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nillable_element: EchoNillableElement = field(
            metadata={
                "name": "echoNillableElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNillableElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNillableElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nillable_element: EchoNillableElement | None = field(
            default=None,
            metadata={
                "name": "echoNillableElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoNillableElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNillableOptionalElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNillableOptionalElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nillable_optional_element: EchoNillableOptionalElement = field(
            metadata={
                "name": "echoNillableOptionalElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNillableOptionalElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNillableOptionalElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nillable_optional_element: EchoNillableOptionalElement | None = (
            field(
                default=None,
                metadata={
                    "name": "echoNillableOptionalElement",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoNillableOptionalElementOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoNonIdentifierName:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNonIdentifierName"
    input = PortTypeEchoNonIdentifierNameInput
    output = PortTypeEchoNonIdentifierNameOutput


@dataclass(kw_only=True)
class PortTypeEchoNonNegativeIntegerAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNonNegativeIntegerAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_non_negative_integer_attribute: EchoNonNegativeIntegerAttribute = field(
            metadata={
                "name": "echoNonNegativeIntegerAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNonNegativeIntegerAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNonNegativeIntegerAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_non_negative_integer_attribute: (
            EchoNonNegativeIntegerAttribute | None
        ) = field(
            default=None,
            metadata={
                "name": "echoNonNegativeIntegerAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoNonNegativeIntegerAttributeOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoNonNegativeIntegerElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNonNegativeIntegerElement"
    input = PortTypeEchoNonNegativeIntegerElementInput
    output = PortTypeEchoNonNegativeIntegerElementOutput


@dataclass(kw_only=True)
class PortTypeEchoNonNegativeIntegerEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNonNegativeIntegerEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_non_negative_integer_enumeration_type: EchoNonNegativeIntegerEnumerationType = field(
            metadata={
                "name": "echoNonNegativeIntegerEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNonNegativeIntegerEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNonNegativeIntegerEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_non_negative_integer_enumeration_type: (
            EchoNonNegativeIntegerEnumerationType | None
        ) = field(
            default=None,
            metadata={
                "name": "echoNonNegativeIntegerEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoNonNegativeIntegerEnumerationTypeOutput.Body.Fault
            | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoNonNegativeIntegerSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNonNegativeIntegerSimpleTypePattern"
    input = PortTypeEchoNonNegativeIntegerSimpleTypePatternInput
    output = PortTypeEchoNonNegativeIntegerSimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoNonPositiveIntegerAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNonPositiveIntegerAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_non_positive_integer_attribute: EchoNonPositiveIntegerAttribute = field(
            metadata={
                "name": "echoNonPositiveIntegerAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNonPositiveIntegerAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNonPositiveIntegerAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_non_positive_integer_attribute: (
            EchoNonPositiveIntegerAttribute | None
        ) = field(
            default=None,
            metadata={
                "name": "echoNonPositiveIntegerAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoNonPositiveIntegerAttributeOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoNonPositiveIntegerElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNonPositiveIntegerElement"
    input = PortTypeEchoNonPositiveIntegerElementInput
    output = PortTypeEchoNonPositiveIntegerElementOutput


@dataclass(kw_only=True)
class PortTypeEchoNormalizedStringAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNormalizedStringAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_normalized_string_attribute: EchoNormalizedStringAttribute = field(
            metadata={
                "name": "echoNormalizedStringAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNormalizedStringAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNormalizedStringAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_normalized_string_attribute: (
            EchoNormalizedStringAttribute | None
        ) = field(
            default=None,
            metadata={
                "name": "echoNormalizedStringAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoNormalizedStringAttributeOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoNormalizedStringElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNormalizedStringElement"
    input = PortTypeEchoNormalizedStringElementInput
    output = PortTypeEchoNormalizedStringElementOutput


@dataclass(kw_only=True)
class PortTypeEchoNotMixedInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNotMixedInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_not_mixed: EchoNotMixed = field(
            metadata={
                "name": "echoNotMixed",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNotMixedOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNotMixedOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_not_mixed: EchoNotMixed | None = field(
            default=None,
            metadata={
                "name": "echoNotMixed",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoNotMixedOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNotNillableElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNotNillableElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_not_nillable_element: EchoNotNillableElement = field(
            metadata={
                "name": "echoNotNillableElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNotNillableElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNotNillableElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_not_nillable_element: EchoNotNillableElement | None = field(
            default=None,
            metadata={
                "name": "echoNotNillableElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoNotNillableElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoNullEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNullEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_null_enumeration_type: EchoNullEnumerationType = field(
            metadata={
                "name": "echoNullEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNullEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNullEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_null_enumeration_type: EchoNullEnumerationType | None = field(
            default=None,
            metadata={
                "name": "echoNullEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoNullEnumerationTypeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoPositiveIntegerAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoPositiveIntegerAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_positive_integer_attribute: EchoPositiveIntegerAttribute = field(
            metadata={
                "name": "echoPositiveIntegerAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoPositiveIntegerAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoPositiveIntegerAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_positive_integer_attribute: (
            EchoPositiveIntegerAttribute | None
        ) = field(
            default=None,
            metadata={
                "name": "echoPositiveIntegerAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoPositiveIntegerAttributeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoPositiveIntegerElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoPositiveIntegerElement"
    input = PortTypeEchoPositiveIntegerElementInput
    output = PortTypeEchoPositiveIntegerElementOutput


@dataclass(kw_only=True)
class PortTypeEchoPositiveIntegerEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoPositiveIntegerEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_positive_integer_enumeration_type: EchoPositiveIntegerEnumerationType = field(
            metadata={
                "name": "echoPositiveIntegerEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoPositiveIntegerEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoPositiveIntegerEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_positive_integer_enumeration_type: (
            EchoPositiveIntegerEnumerationType | None
        ) = field(
            default=None,
            metadata={
                "name": "echoPositiveIntegerEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoPositiveIntegerEnumerationTypeOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoPositiveIntegerSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoPositiveIntegerSimpleTypePattern"
    input = PortTypeEchoPositiveIntegerSimpleTypePatternInput
    output = PortTypeEchoPositiveIntegerSimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoPrecisionDecimalInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoPrecisionDecimalInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_precision_decimal: EchoPrecisionDecimal = field(
            metadata={
                "name": "echoPrecisionDecimal",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoPrecisionDecimalOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoPrecisionDecimalOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_precision_decimal: EchoPrecisionDecimal | None = field(
            default=None,
            metadata={
                "name": "echoPrecisionDecimal",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoPrecisionDecimalOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoQnameAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoQNameAttribute"
    input = PortTypeEchoQnameAttributeInput
    output = PortTypeEchoQnameAttributeOutput


class PortTypeEchoQnameElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoQNameElement"
    )
    input = PortTypeEchoQnameElementInput
    output = PortTypeEchoQnameElementOutput


class PortTypeEchoRestrictedLength:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoRestrictedLength"
    input = PortTypeEchoRestrictedLengthInput
    output = PortTypeEchoRestrictedLengthOutput


class PortTypeEchoRestrictedMaxExclusive:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoRestrictedMaxExclusive"
    input = PortTypeEchoRestrictedMaxExclusiveInput
    output = PortTypeEchoRestrictedMaxExclusiveOutput


class PortTypeEchoRestrictedMaxInclusive:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoRestrictedMaxInclusive"
    input = PortTypeEchoRestrictedMaxInclusiveInput
    output = PortTypeEchoRestrictedMaxInclusiveOutput


class PortTypeEchoRestrictedMaxLength:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoRestrictedMaxLength"
    input = PortTypeEchoRestrictedMaxLengthInput
    output = PortTypeEchoRestrictedMaxLengthOutput


class PortTypeEchoRestrictedMinExclusive:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoRestrictedMinExclusive"
    input = PortTypeEchoRestrictedMinExclusiveInput
    output = PortTypeEchoRestrictedMinExclusiveOutput


class PortTypeEchoRestrictedMinInclusive:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoRestrictedMinInclusive"
    input = PortTypeEchoRestrictedMinInclusiveInput
    output = PortTypeEchoRestrictedMinInclusiveOutput


class PortTypeEchoRestrictedMinLength:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoRestrictedMinLength"
    input = PortTypeEchoRestrictedMinLengthInput
    output = PortTypeEchoRestrictedMinLengthOutput


class PortTypeEchoRestrictedStringMaxLength:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoRestrictedStringMaxLength"
    input = PortTypeEchoRestrictedStringMaxLengthInput
    output = PortTypeEchoRestrictedStringMaxLengthOutput


class PortTypeEchoRestrictedStringMinLength:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoRestrictedStringMinLength"
    input = PortTypeEchoRestrictedStringMinLengthInput
    output = PortTypeEchoRestrictedStringMinLengthOutput


class PortTypeEchoRestrictedStringMinMaxLength:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoRestrictedStringMinMaxLength"
    input = PortTypeEchoRestrictedStringMinMaxLengthInput
    output = PortTypeEchoRestrictedStringMinMaxLengthOutput


@dataclass(kw_only=True)
class PortTypeEchoSequenceAnyStrictInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceAnyStrictInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_any_strict: EchoSequenceAnyStrict = field(
            metadata={
                "name": "echoSequenceAnyStrict",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSequenceAnyStrictOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceAnyStrictOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_any_strict: EchoSequenceAnyStrict | None = field(
            default=None,
            metadata={
                "name": "echoSequenceAnyStrict",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoSequenceAnyStrictOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoSequenceChoiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceChoiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_choice: EchoSequenceChoice = field(
            metadata={
                "name": "echoSequenceChoice",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSequenceChoiceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceChoiceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_choice: EchoSequenceChoice | None = field(
            default=None,
            metadata={
                "name": "echoSequenceChoice",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoSequenceChoiceOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoSequenceElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_element: EchoSequenceElement = field(
            metadata={
                "name": "echoSequenceElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSequenceElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_element: EchoSequenceElement | None = field(
            default=None,
            metadata={
                "name": "echoSequenceElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoSequenceElementOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMaxOccurs1Input:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMaxOccurs1Input.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_max_occurs1: EchoSequenceMaxOccurs1 = field(
            metadata={
                "name": "echoSequenceMaxOccurs1",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMaxOccurs1Output:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMaxOccurs1Output.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_max_occurs1: EchoSequenceMaxOccurs1 | None = field(
            default=None,
            metadata={
                "name": "echoSequenceMaxOccurs1",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoSequenceMaxOccurs1Output.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMaxOccursFiniteInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMaxOccursFiniteInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_max_occurs_finite: EchoSequenceMaxOccursFinite = field(
            metadata={
                "name": "echoSequenceMaxOccursFinite",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMaxOccursFiniteOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMaxOccursFiniteOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_max_occurs_finite: EchoSequenceMaxOccursFinite | None = (
            field(
                default=None,
                metadata={
                    "name": "echoSequenceMaxOccursFinite",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoSequenceMaxOccursFiniteOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMaxOccursUnboundedInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMaxOccursUnboundedInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_max_occurs_unbounded: EchoSequenceMaxOccursUnbounded = field(
            metadata={
                "name": "echoSequenceMaxOccursUnbounded",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMaxOccursUnboundedOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMaxOccursUnboundedOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_max_occurs_unbounded: (
            EchoSequenceMaxOccursUnbounded | None
        ) = field(
            default=None,
            metadata={
                "name": "echoSequenceMaxOccursUnbounded",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoSequenceMaxOccursUnboundedOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMinOccurs0MaxOccursUnboundedInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMinOccurs0MaxOccursUnboundedInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_min_occurs0_max_occurs_unbounded: EchoSequenceMinOccurs0MaxOccursUnbounded = field(
            metadata={
                "name": "echoSequenceMinOccurs0MaxOccursUnbounded",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMinOccurs0MaxOccursUnboundedOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMinOccurs0MaxOccursUnboundedOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_min_occurs0_max_occurs_unbounded: (
            EchoSequenceMinOccurs0MaxOccursUnbounded | None
        ) = field(
            default=None,
            metadata={
                "name": "echoSequenceMinOccurs0MaxOccursUnbounded",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoSequenceMinOccurs0MaxOccursUnboundedOutput.Body.Fault
            | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMinOccurs0Input:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMinOccurs0Input.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_min_occurs0: EchoSequenceMinOccurs0 = field(
            metadata={
                "name": "echoSequenceMinOccurs0",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMinOccurs0Output:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMinOccurs0Output.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_min_occurs0: EchoSequenceMinOccurs0 | None = field(
            default=None,
            metadata={
                "name": "echoSequenceMinOccurs0",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoSequenceMinOccurs0Output.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMinOccurs1MaxOccursUnboundedInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMinOccurs1MaxOccursUnboundedInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_min_occurs1_max_occurs_unbounded: EchoSequenceMinOccurs1MaxOccursUnbounded = field(
            metadata={
                "name": "echoSequenceMinOccurs1MaxOccursUnbounded",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMinOccurs1MaxOccursUnboundedOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMinOccurs1MaxOccursUnboundedOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_min_occurs1_max_occurs_unbounded: (
            EchoSequenceMinOccurs1MaxOccursUnbounded | None
        ) = field(
            default=None,
            metadata={
                "name": "echoSequenceMinOccurs1MaxOccursUnbounded",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoSequenceMinOccurs1MaxOccursUnboundedOutput.Body.Fault
            | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMinOccurs1Input:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMinOccurs1Input.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_min_occurs1: EchoSequenceMinOccurs1 = field(
            metadata={
                "name": "echoSequenceMinOccurs1",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMinOccurs1Output:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMinOccurs1Output.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_min_occurs1: EchoSequenceMinOccurs1 | None = field(
            default=None,
            metadata={
                "name": "echoSequenceMinOccurs1",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoSequenceMinOccurs1Output.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMinOccursFiniteInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMinOccursFiniteInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_min_occurs_finite: EchoSequenceMinOccursFinite = field(
            metadata={
                "name": "echoSequenceMinOccursFinite",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSequenceMinOccursFiniteOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceMinOccursFiniteOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_min_occurs_finite: EchoSequenceMinOccursFinite | None = (
            field(
                default=None,
                metadata={
                    "name": "echoSequenceMinOccursFinite",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoSequenceMinOccursFiniteOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoSequenceSequenceElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceSequenceElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_sequence_element: EchoSequenceSequenceElement = field(
            metadata={
                "name": "echoSequenceSequenceElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSequenceSequenceElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceSequenceElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_sequence_element: EchoSequenceSequenceElement | None = (
            field(
                default=None,
                metadata={
                    "name": "echoSequenceSequenceElement",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoSequenceSequenceElementOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoSequenceSingleRepeatedElementInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceSingleRepeatedElementInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_single_repeated_element: EchoSequenceSingleRepeatedElement = field(
            metadata={
                "name": "echoSequenceSingleRepeatedElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSequenceSingleRepeatedElementOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSequenceSingleRepeatedElementOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_sequence_single_repeated_element: (
            EchoSequenceSingleRepeatedElement | None
        ) = field(
            default=None,
            metadata={
                "name": "echoSequenceSingleRepeatedElement",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoSequenceSingleRepeatedElementOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoShortAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoShortAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_short_attribute: EchoShortAttribute = field(
            metadata={
                "name": "echoShortAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoShortAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoShortAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_short_attribute: EchoShortAttribute | None = field(
            default=None,
            metadata={
                "name": "echoShortAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoShortAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoShortElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoShortElement"
    )
    input = PortTypeEchoShortElementInput
    output = PortTypeEchoShortElementOutput


@dataclass(kw_only=True)
class PortTypeEchoShortEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoShortEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_short_enumeration_type: EchoShortEnumerationType = field(
            metadata={
                "name": "echoShortEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoShortEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoShortEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_short_enumeration_type: EchoShortEnumerationType | None = field(
            default=None,
            metadata={
                "name": "echoShortEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoShortEnumerationTypeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoShortSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoShortSimpleTypePattern"
    input = PortTypeEchoShortSimpleTypePatternInput
    output = PortTypeEchoShortSimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoSimpleContentAnyAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSimpleContentAnyAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_simple_content_any_attribute: EchoSimpleContentAnyAttribute = field(
            metadata={
                "name": "echoSimpleContentAnyAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSimpleContentAnyAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSimpleContentAnyAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_simple_content_any_attribute: (
            EchoSimpleContentAnyAttribute | None
        ) = field(
            default=None,
            metadata={
                "name": "echoSimpleContentAnyAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoSimpleContentAnyAttributeOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoSimpleTypeAttributesInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSimpleTypeAttributesInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_simple_type_attributes: EchoSimpleTypeAttributes = field(
            metadata={
                "name": "echoSimpleTypeAttributes",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSimpleTypeAttributesOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSimpleTypeAttributesOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_simple_type_attributes: EchoSimpleTypeAttributes | None = field(
            default=None,
            metadata={
                "name": "echoSimpleTypeAttributes",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoSimpleTypeAttributesOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoSimpleTypeEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSimpleTypeEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_simple_type_enumeration_type: EchoSimpleTypeEnumerationType = field(
            metadata={
                "name": "echoSimpleTypeEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSimpleTypeEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSimpleTypeEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_simple_type_enumeration_type: (
            EchoSimpleTypeEnumerationType | None
        ) = field(
            default=None,
            metadata={
                "name": "echoSimpleTypeEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoSimpleTypeEnumerationTypeOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoSimpleTypeRenamed:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSimpleTypeRenamed"
    input = PortTypeEchoSimpleTypeRenamedInput
    output = PortTypeEchoSimpleTypeRenamedOutput


@dataclass(kw_only=True)
class PortTypeEchoStringAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoStringAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_string_attribute: EchoStringAttribute = field(
            metadata={
                "name": "echoStringAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoStringAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoStringAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_string_attribute: EchoStringAttribute | None = field(
            default=None,
            metadata={
                "name": "echoStringAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoStringAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoStringElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoStringElement"
    input = PortTypeEchoStringElementInput
    output = PortTypeEchoStringElementOutput


@dataclass(kw_only=True)
class PortTypeEchoStringEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoStringEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_string_enumeration_type: EchoStringEnumerationType = field(
            metadata={
                "name": "echoStringEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoStringEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoStringEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_string_enumeration_type: EchoStringEnumerationType | None = field(
            default=None,
            metadata={
                "name": "echoStringEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoStringEnumerationTypeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoStringSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoStringSimpleTypePattern"
    input = PortTypeEchoStringSimpleTypePatternInput
    output = PortTypeEchoStringSimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoSubstitutionGroupInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSubstitutionGroupInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_substitution_group: EchoSubstitutionGroup = field(
            metadata={
                "name": "echoSubstitutionGroup",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoSubstitutionGroupOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoSubstitutionGroupOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_substitution_group: EchoSubstitutionGroup | None = field(
            default=None,
            metadata={
                "name": "echoSubstitutionGroup",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoSubstitutionGroupOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoTimeAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoTimeAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_time_attribute: EchoTimeAttribute = field(
            metadata={
                "name": "echoTimeAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoTimeAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoTimeAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_time_attribute: EchoTimeAttribute | None = field(
            default=None,
            metadata={
                "name": "echoTimeAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoTimeAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoTimeElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoTimeElement"
    )
    input = PortTypeEchoTimeElementInput
    output = PortTypeEchoTimeElementOutput


@dataclass(kw_only=True)
class PortTypeEchoTokenAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoTokenAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_token_attribute: EchoTokenAttribute = field(
            metadata={
                "name": "echoTokenAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoTokenAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoTokenAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_token_attribute: EchoTokenAttribute | None = field(
            default=None,
            metadata={
                "name": "echoTokenAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoTokenAttributeOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoTokenElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoTokenElement"
    )
    input = PortTypeEchoTokenElementInput
    output = PortTypeEchoTokenElementOutput


@dataclass(kw_only=True)
class PortTypeEchoTokenEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoTokenEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_token_enumeration_type: EchoTokenEnumerationType = field(
            metadata={
                "name": "echoTokenEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoTokenEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoTokenEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_token_enumeration_type: EchoTokenEnumerationType | None = field(
            default=None,
            metadata={
                "name": "echoTokenEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoTokenEnumerationTypeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoTokenSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoTokenSimpleTypePattern"
    input = PortTypeEchoTokenSimpleTypePatternInput
    output = PortTypeEchoTokenSimpleTypePatternOutput


class PortTypeEchoUnionDateString:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnionDateString"
    input = PortTypeEchoUnionDateStringInput
    output = PortTypeEchoUnionDateStringOutput


class PortTypeEchoUnionMemberTypes:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnionMemberTypes"
    input = PortTypeEchoUnionMemberTypesInput
    output = PortTypeEchoUnionMemberTypesOutput


class PortTypeEchoUnionSimpleAndMemberTypes:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnionSimpleAndMemberTypes"
    input = PortTypeEchoUnionSimpleAndMemberTypesInput
    output = PortTypeEchoUnionSimpleAndMemberTypesOutput


class PortTypeEchoUnionSimpleDateString:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnionSimpleDateString"
    input = PortTypeEchoUnionSimpleDateStringInput
    output = PortTypeEchoUnionSimpleDateStringOutput


@dataclass(kw_only=True)
class PortTypeEchoUniqueInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUniqueInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unique: EchoUnique = field(
            metadata={
                "name": "echoUnique",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUniqueOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUniqueOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unique: EchoUnique | None = field(
            default=None,
            metadata={
                "name": "echoUnique",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoUniqueOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedByteAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedByteAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_byte_attribute: EchoUnsignedByteAttribute = field(
            metadata={
                "name": "echoUnsignedByteAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedByteAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedByteAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_byte_attribute: EchoUnsignedByteAttribute | None = field(
            default=None,
            metadata={
                "name": "echoUnsignedByteAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoUnsignedByteAttributeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoUnsignedByteElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnsignedByteElement"
    input = PortTypeEchoUnsignedByteElementInput
    output = PortTypeEchoUnsignedByteElementOutput


@dataclass(kw_only=True)
class PortTypeEchoUnsignedIntAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedIntAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_int_attribute: EchoUnsignedIntAttribute = field(
            metadata={
                "name": "echoUnsignedIntAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedIntAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedIntAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_int_attribute: EchoUnsignedIntAttribute | None = field(
            default=None,
            metadata={
                "name": "echoUnsignedIntAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoUnsignedIntAttributeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoUnsignedIntElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnsignedIntElement"
    input = PortTypeEchoUnsignedIntElementInput
    output = PortTypeEchoUnsignedIntElementOutput


@dataclass(kw_only=True)
class PortTypeEchoUnsignedIntEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedIntEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_int_enumeration_type: EchoUnsignedIntEnumerationType = field(
            metadata={
                "name": "echoUnsignedIntEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedIntEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedIntEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_int_enumeration_type: (
            EchoUnsignedIntEnumerationType | None
        ) = field(
            default=None,
            metadata={
                "name": "echoUnsignedIntEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoUnsignedIntEnumerationTypeOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoUnsignedIntSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnsignedIntSimpleTypePattern"
    input = PortTypeEchoUnsignedIntSimpleTypePatternInput
    output = PortTypeEchoUnsignedIntSimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoUnsignedLongAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedLongAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_long_attribute: EchoUnsignedLongAttribute = field(
            metadata={
                "name": "echoUnsignedLongAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedLongAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedLongAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_long_attribute: EchoUnsignedLongAttribute | None = field(
            default=None,
            metadata={
                "name": "echoUnsignedLongAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoUnsignedLongAttributeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoUnsignedLongElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnsignedLongElement"
    input = PortTypeEchoUnsignedLongElementInput
    output = PortTypeEchoUnsignedLongElementOutput


@dataclass(kw_only=True)
class PortTypeEchoUnsignedLongEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedLongEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_long_enumeration_type: EchoUnsignedLongEnumerationType = field(
            metadata={
                "name": "echoUnsignedLongEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedLongEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedLongEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_long_enumeration_type: (
            EchoUnsignedLongEnumerationType | None
        ) = field(
            default=None,
            metadata={
                "name": "echoUnsignedLongEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoUnsignedLongEnumerationTypeOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoUnsignedLongSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnsignedLongSimpleTypePattern"
    input = PortTypeEchoUnsignedLongSimpleTypePatternInput
    output = PortTypeEchoUnsignedLongSimpleTypePatternOutput


@dataclass(kw_only=True)
class PortTypeEchoUnsignedShortAttributeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedShortAttributeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_short_attribute: EchoUnsignedShortAttribute = field(
            metadata={
                "name": "echoUnsignedShortAttribute",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedShortAttributeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedShortAttributeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_short_attribute: EchoUnsignedShortAttribute | None = (
            field(
                default=None,
                metadata={
                    "name": "echoUnsignedShortAttribute",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoUnsignedShortAttributeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoUnsignedShortElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnsignedShortElement"
    input = PortTypeEchoUnsignedShortElementInput
    output = PortTypeEchoUnsignedShortElementOutput


@dataclass(kw_only=True)
class PortTypeEchoUnsignedShortEnumerationTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedShortEnumerationTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_short_enumeration_type: EchoUnsignedShortEnumerationType = field(
            metadata={
                "name": "echoUnsignedShortEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoUnsignedShortEnumerationTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoUnsignedShortEnumerationTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_unsigned_short_enumeration_type: (
            EchoUnsignedShortEnumerationType | None
        ) = field(
            default=None,
            metadata={
                "name": "echoUnsignedShortEnumerationType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoUnsignedShortEnumerationTypeOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoUnsignedShortSimpleTypePattern:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnsignedShortSimpleTypePattern"
    input = PortTypeEchoUnsignedShortSimpleTypePatternInput
    output = PortTypeEchoUnsignedShortSimpleTypePatternOutput


@dataclass(kw_only=True)
class EchoComplexTypeAttributeExtension:
    class Meta:
        name = "echoComplexTypeAttributeExtension"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    complex_type_attribute_extension: ComplexTypeAttributeExtension = field(
        metadata={
            "name": "complexTypeAttributeExtension",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoComplexTypeSequenceChoice:
    class Meta:
        name = "echoComplexTypeSequenceChoice"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    mortgage: Mortgage = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoComplexTypeSequenceExtension:
    class Meta:
        name = "echoComplexTypeSequenceExtension"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    complex_type_sequence_extension: ComplexTypeSequenceExtension = field(
        metadata={
            "name": "complexTypeSequenceExtension",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementReference:
    class Meta:
        name = "echoElementReference"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    customer_name: CustomerName = field(
        metadata={
            "name": "customerName",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoElementTypeReference:
    class Meta:
        name = "echoElementTypeReference"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    element_type_reference: ElementTypeReference = field(
        metadata={
            "name": "elementTypeReference",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoExtendedSequenceLax:
    class Meta:
        name = "echoExtendedSequenceLax"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    extended_sequence_lax: ExtendedSequenceLax = field(
        metadata={
            "name": "extendedSequenceLax",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoExtendedSequenceLaxAny:
    class Meta:
        name = "echoExtendedSequenceLaxAny"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    extended_sequence_lax_any: ExtendedSequenceLaxAny = field(
        metadata={
            "name": "extendedSequenceLaxAny",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoExtendedSequenceLaxOther:
    class Meta:
        name = "echoExtendedSequenceLaxOther"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    extended_sequence_lax_other: ExtendedSequenceLaxOther = field(
        metadata={
            "name": "extendedSequenceLaxOther",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoExtendedSequenceSkip:
    class Meta:
        name = "echoExtendedSequenceSkip"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    extended_sequence_skip: ExtendedSequenceSkip = field(
        metadata={
            "name": "extendedSequenceSkip",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoExtendedSequenceSkipAny:
    class Meta:
        name = "echoExtendedSequenceSkipAny"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    extended_sequence_skip_any: ExtendedSequenceSkipAny = field(
        metadata={
            "name": "extendedSequenceSkipAny",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoExtendedSequenceSkipOther:
    class Meta:
        name = "echoExtendedSequenceSkipOther"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    extended_sequence_skip_other: ExtendedSequenceSkipOther = field(
        metadata={
            "name": "extendedSequenceSkipOther",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoExtendedSequenceStrict:
    class Meta:
        name = "echoExtendedSequenceStrict"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    extended_sequence_strict: ExtendedSequenceStrict = field(
        metadata={
            "name": "extendedSequenceStrict",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoExtendedSequenceStrictAny:
    class Meta:
        name = "echoExtendedSequenceStrictAny"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    extended_sequence_strict_any: ExtendedSequenceStrictAny = field(
        metadata={
            "name": "extendedSequenceStrictAny",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoExtendedSequenceStrictOther:
    class Meta:
        name = "echoExtendedSequenceStrictOther"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    extended_sequence_strict_other: ExtendedSequenceStrictOther = field(
        metadata={
            "name": "extendedSequenceStrictOther",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalAttributeSimpleType:
    class Meta:
        name = "echoGlobalAttributeSimpleType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_attribute_simple_type: GlobalAttributeSimpleType = field(
        metadata={
            "name": "globalAttributeSimpleType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoGlobalComplexTypeAbstract:
    class Meta:
        name = "echoGlobalComplexTypeAbstract"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_complex_type_abstract: GlobalComplexTypeAbstract = field(
        metadata={
            "name": "globalComplexTypeAbstract",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoLocalAttributeSimpleType:
    class Meta:
        name = "echoLocalAttributeSimpleType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    local_attribute_simple_type: LocalAttributeSimpleType = field(
        metadata={
            "name": "localAttributeSimpleType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoLocalElementSimpleType:
    class Meta:
        name = "echoLocalElementSimpleType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    local_element_simple_type: LocalElementSimpleType = field(
        metadata={
            "name": "localElementSimpleType",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoNestedSequenceElementList:
    class Meta:
        name = "echoNestedSequenceElementList"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    nested_sequence_element_list: NestedSequenceElementList = field(
        metadata={
            "name": "nestedSequenceElementList",
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class EchoTypeSubstitutionUsingXsiType:
    class Meta:
        name = "echoTypeSubstitutionUsingXsiType"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    assembly: Assembly = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class GlobalElementAbstract(GlobalElementAbstract1):
    class Meta:
        name = "globalElementAbstract"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"


class PortTypeEchoAllElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAllElement"
    )
    input = PortTypeEchoAllElementInput
    output = PortTypeEchoAllElementOutput


class PortTypeEchoAnyAttributeLax:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAnyAttributeLax"
    input = PortTypeEchoAnyAttributeLaxInput
    output = PortTypeEchoAnyAttributeLaxOutput


class PortTypeEchoAnyAttributeOtherLax:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAnyAttributeOtherLax"
    input = PortTypeEchoAnyAttributeOtherLaxInput
    output = PortTypeEchoAnyAttributeOtherLaxOutput


class PortTypeEchoAnyAttributeOtherSkip:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAnyAttributeOtherSkip"
    input = PortTypeEchoAnyAttributeOtherSkipInput
    output = PortTypeEchoAnyAttributeOtherSkipOutput


class PortTypeEchoAnyAttributeOtherStrict:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAnyAttributeOtherStrict"
    input = PortTypeEchoAnyAttributeOtherStrictInput
    output = PortTypeEchoAnyAttributeOtherStrictOutput


class PortTypeEchoAnyAttributeSkip:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAnyAttributeSkip"
    input = PortTypeEchoAnyAttributeSkipInput
    output = PortTypeEchoAnyAttributeSkipOutput


class PortTypeEchoAnyAttributeStrict:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAnyAttributeStrict"
    input = PortTypeEchoAnyAttributeStrictInput
    output = PortTypeEchoAnyAttributeStrictOutput


class PortTypeEchoAnySimpleTypeAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAnySimpleTypeAttribute"
    input = PortTypeEchoAnySimpleTypeAttributeInput
    output = PortTypeEchoAnySimpleTypeAttributeOutput


class PortTypeEchoAnyUriattribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAnyURIAttribute"
    input = PortTypeEchoAnyUriattributeInput
    output = PortTypeEchoAnyUriattributeOutput


class PortTypeEchoAttributeDefault:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAttributeDefault"
    input = PortTypeEchoAttributeDefaultInput
    output = PortTypeEchoAttributeDefaultOutput


class PortTypeEchoAttributeElementNameClash:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAttributeElementNameClash"
    input = PortTypeEchoAttributeElementNameClashInput
    output = PortTypeEchoAttributeElementNameClashOutput


class PortTypeEchoAttributeFixed:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAttributeFixed"
    input = PortTypeEchoAttributeFixedInput
    output = PortTypeEchoAttributeFixedOutput


class PortTypeEchoAttributeFormQualified:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAttributeFormQualified"
    input = PortTypeEchoAttributeFormQualifiedInput
    output = PortTypeEchoAttributeFormQualifiedOutput


class PortTypeEchoAttributeFormUnqualified:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAttributeFormUnqualified"
    input = PortTypeEchoAttributeFormUnqualifiedInput
    output = PortTypeEchoAttributeFormUnqualifiedOutput


class PortTypeEchoAttributeGroup:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAttributeGroup"
    input = PortTypeEchoAttributeGroupInput
    output = PortTypeEchoAttributeGroupOutput


class PortTypeEchoAttributeOptional:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAttributeOptional"
    input = PortTypeEchoAttributeOptionalInput
    output = PortTypeEchoAttributeOptionalOutput


class PortTypeEchoAttributeReference:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAttributeReference"
    input = PortTypeEchoAttributeReferenceInput
    output = PortTypeEchoAttributeReferenceOutput


class PortTypeEchoAttributeRequired:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAttributeRequired"
    input = PortTypeEchoAttributeRequiredInput
    output = PortTypeEchoAttributeRequiredOutput


class PortTypeEchoAttributeTypeReference:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoAttributeTypeReference"
    input = PortTypeEchoAttributeTypeReferenceInput
    output = PortTypeEchoAttributeTypeReferenceOutput


class PortTypeEchoBareVector:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoBareVector"
    )
    input = PortTypeEchoBareVectorInput
    output = PortTypeEchoBareVectorOutput


class PortTypeEchoBase64BinaryAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoBase64BinaryAttribute"
    input = PortTypeEchoBase64BinaryAttributeInput
    output = PortTypeEchoBase64BinaryAttributeOutput


class PortTypeEchoBooleanAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoBooleanAttribute"
    input = PortTypeEchoBooleanAttributeInput
    output = PortTypeEchoBooleanAttributeOutput


class PortTypeEchoByteAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoByteAttribute"
    input = PortTypeEchoByteAttributeInput
    output = PortTypeEchoByteAttributeOutput


class PortTypeEchoChoiceChoice:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoChoiceChoice"
    )
    input = PortTypeEchoChoiceChoiceInput
    output = PortTypeEchoChoiceChoiceOutput


class PortTypeEchoChoiceElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoChoiceElement"
    input = PortTypeEchoChoiceElementInput
    output = PortTypeEchoChoiceElementOutput


class PortTypeEchoChoiceMaxOccursFinite:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoChoiceMaxOccursFinite"
    input = PortTypeEchoChoiceMaxOccursFiniteInput
    output = PortTypeEchoChoiceMaxOccursFiniteOutput


class PortTypeEchoChoiceMaxOccursUnbounded:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoChoiceMaxOccursUnbounded"
    input = PortTypeEchoChoiceMaxOccursUnboundedInput
    output = PortTypeEchoChoiceMaxOccursUnboundedOutput


class PortTypeEchoChoiceMinOccurs0:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoChoiceMinOccurs0"
    input = PortTypeEchoChoiceMinOccurs0Input
    output = PortTypeEchoChoiceMinOccurs0Output


class PortTypeEchoChoiceMinOccursFinite:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoChoiceMinOccursFinite"
    input = PortTypeEchoChoiceMinOccursFiniteInput
    output = PortTypeEchoChoiceMinOccursFiniteOutput


class PortTypeEchoChoiceSequence:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoChoiceSequence"
    input = PortTypeEchoChoiceSequenceInput
    output = PortTypeEchoChoiceSequenceOutput


class PortTypeEchoComplexTypeAll:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoComplexTypeAll"
    input = PortTypeEchoComplexTypeAllInput
    output = PortTypeEchoComplexTypeAllOutput


class PortTypeEchoComplexTypeAnyAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoComplexTypeAnyAttribute"
    input = PortTypeEchoComplexTypeAnyAttributeInput
    output = PortTypeEchoComplexTypeAnyAttributeOutput


class PortTypeEchoComplexTypeAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoComplexTypeAttribute"
    input = PortTypeEchoComplexTypeAttributeInput
    output = PortTypeEchoComplexTypeAttributeOutput


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeAttributeExtensionInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeAttributeExtensionInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_attribute_extension: EchoComplexTypeAttributeExtension = field(
            metadata={
                "name": "echoComplexTypeAttributeExtension",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeAttributeExtensionOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeAttributeExtensionOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_attribute_extension: (
            EchoComplexTypeAttributeExtension | None
        ) = field(
            default=None,
            metadata={
                "name": "echoComplexTypeAttributeExtension",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoComplexTypeAttributeExtensionOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoComplexTypeChoice:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoComplexTypeChoice"
    input = PortTypeEchoComplexTypeChoiceInput
    output = PortTypeEchoComplexTypeChoiceOutput


class PortTypeEchoComplexTypeConcrete:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoComplexTypeConcrete"
    input = PortTypeEchoComplexTypeConcreteInput
    output = PortTypeEchoComplexTypeConcreteOutput


class PortTypeEchoComplexTypeOnlyAttributeGroup:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoComplexTypeOnlyAttributeGroup"
    input = PortTypeEchoComplexTypeOnlyAttributeGroupInput
    output = PortTypeEchoComplexTypeOnlyAttributeGroupOutput


class PortTypeEchoComplexTypeOnlyAttributes:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoComplexTypeOnlyAttributes"
    input = PortTypeEchoComplexTypeOnlyAttributesInput
    output = PortTypeEchoComplexTypeOnlyAttributesOutput


class PortTypeEchoComplexTypeSequence:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoComplexTypeSequence"
    input = PortTypeEchoComplexTypeSequenceInput
    output = PortTypeEchoComplexTypeSequenceOutput


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeSequenceChoiceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeSequenceChoiceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_sequence_choice: EchoComplexTypeSequenceChoice = field(
            metadata={
                "name": "echoComplexTypeSequenceChoice",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeSequenceChoiceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeSequenceChoiceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_sequence_choice: (
            EchoComplexTypeSequenceChoice | None
        ) = field(
            default=None,
            metadata={
                "name": "echoComplexTypeSequenceChoice",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoComplexTypeSequenceChoiceOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeSequenceExtensionInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeSequenceExtensionInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_sequence_extension: EchoComplexTypeSequenceExtension = field(
            metadata={
                "name": "echoComplexTypeSequenceExtension",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoComplexTypeSequenceExtensionOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoComplexTypeSequenceExtensionOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_complex_type_sequence_extension: (
            EchoComplexTypeSequenceExtension | None
        ) = field(
            default=None,
            metadata={
                "name": "echoComplexTypeSequenceExtension",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoComplexTypeSequenceExtensionOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoDateAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDateAttribute"
    input = PortTypeEchoDateAttributeInput
    output = PortTypeEchoDateAttributeOutput


class PortTypeEchoDateTimeAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDateTimeAttribute"
    input = PortTypeEchoDateTimeAttributeInput
    output = PortTypeEchoDateTimeAttributeOutput


class PortTypeEchoDecimalAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDecimalAttribute"
    input = PortTypeEchoDecimalAttributeInput
    output = PortTypeEchoDecimalAttributeOutput


class PortTypeEchoDecimalEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDecimalEnumerationType"
    input = PortTypeEchoDecimalEnumerationTypeInput
    output = PortTypeEchoDecimalEnumerationTypeOutput


class PortTypeEchoDoubleAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDoubleAttribute"
    input = PortTypeEchoDoubleAttributeInput
    output = PortTypeEchoDoubleAttributeOutput


class PortTypeEchoDoubleEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDoubleEnumerationType"
    input = PortTypeEchoDoubleEnumerationTypeInput
    output = PortTypeEchoDoubleEnumerationTypeOutput


class PortTypeEchoDurationAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoDurationAttribute"
    input = PortTypeEchoDurationAttributeInput
    output = PortTypeEchoDurationAttributeOutput


class PortTypeEchoElementDefault:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementDefault"
    input = PortTypeEchoElementDefaultInput
    output = PortTypeEchoElementDefaultOutput


class PortTypeEchoElementFormQualified:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementFormQualified"
    input = PortTypeEchoElementFormQualifiedInput
    output = PortTypeEchoElementFormQualifiedOutput


class PortTypeEchoElementFormUnqualified:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementFormUnqualified"
    input = PortTypeEchoElementFormUnqualifiedInput
    output = PortTypeEchoElementFormUnqualifiedOutput


class PortTypeEchoElementGroup:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementGroup"
    )
    input = PortTypeEchoElementGroupInput
    output = PortTypeEchoElementGroupOutput


class PortTypeEchoElementMaxOccurs1:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementMaxOccurs1"
    input = PortTypeEchoElementMaxOccurs1Input
    output = PortTypeEchoElementMaxOccurs1Output


class PortTypeEchoElementMaxOccursFinite:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementMaxOccursFinite"
    input = PortTypeEchoElementMaxOccursFiniteInput
    output = PortTypeEchoElementMaxOccursFiniteOutput


class PortTypeEchoElementMaxOccursUnbounded:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementMaxOccursUnbounded"
    input = PortTypeEchoElementMaxOccursUnboundedInput
    output = PortTypeEchoElementMaxOccursUnboundedOutput


class PortTypeEchoElementMinOccurs0:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementMinOccurs0"
    input = PortTypeEchoElementMinOccurs0Input
    output = PortTypeEchoElementMinOccurs0Output


class PortTypeEchoElementMinOccurs0MaxOccursFinite:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementMinOccurs0MaxOccursFinite"
    input = PortTypeEchoElementMinOccurs0MaxOccursFiniteInput
    output = PortTypeEchoElementMinOccurs0MaxOccursFiniteOutput


class PortTypeEchoElementMinOccurs0MaxOccursUnbounded:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementMinOccurs0MaxOccursUnbounded"
    input = PortTypeEchoElementMinOccurs0MaxOccursUnboundedInput
    output = PortTypeEchoElementMinOccurs0MaxOccursUnboundedOutput


class PortTypeEchoElementMinOccurs1:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementMinOccurs1"
    input = PortTypeEchoElementMinOccurs1Input
    output = PortTypeEchoElementMinOccurs1Output


class PortTypeEchoElementMinOccurs1MaxOccursUnbounded:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementMinOccurs1MaxOccursUnbounded"
    input = PortTypeEchoElementMinOccurs1MaxOccursUnboundedInput
    output = PortTypeEchoElementMinOccurs1MaxOccursUnboundedOutput


class PortTypeEchoElementMinOccurs2MaxOccurs2:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementMinOccurs2MaxOccurs2"
    input = PortTypeEchoElementMinOccurs2MaxOccurs2Input
    output = PortTypeEchoElementMinOccurs2MaxOccurs2Output


class PortTypeEchoElementMinOccurs2OrMore:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementMinOccurs2orMore"
    input = PortTypeEchoElementMinOccurs2OrMoreInput
    output = PortTypeEchoElementMinOccurs2OrMoreOutput


class PortTypeEchoElementMinOccursFinite:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementMinOccursFinite"
    input = PortTypeEchoElementMinOccursFiniteInput
    output = PortTypeEchoElementMinOccursFiniteOutput


@dataclass(kw_only=True)
class PortTypeEchoElementReferenceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementReferenceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_reference: EchoElementReference = field(
            metadata={
                "name": "echoElementReference",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementReferenceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementReferenceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_reference: EchoElementReference | None = field(
            default=None,
            metadata={
                "name": "echoElementReference",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoElementReferenceOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoElementTypeReferenceInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementTypeReferenceInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_type_reference: EchoElementTypeReference = field(
            metadata={
                "name": "echoElementTypeReference",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoElementTypeReferenceOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoElementTypeReferenceOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_element_type_reference: EchoElementTypeReference | None = field(
            default=None,
            metadata={
                "name": "echoElementTypeReference",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoElementTypeReferenceOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceLaxAnyInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceLaxAnyInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_lax_any: EchoExtendedSequenceLaxAny = field(
            metadata={
                "name": "echoExtendedSequenceLaxAny",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceLaxAnyOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceLaxAnyOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_lax_any: EchoExtendedSequenceLaxAny | None = (
            field(
                default=None,
                metadata={
                    "name": "echoExtendedSequenceLaxAny",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoExtendedSequenceLaxAnyOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceLaxOtherInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceLaxOtherInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_lax_other: EchoExtendedSequenceLaxOther = field(
            metadata={
                "name": "echoExtendedSequenceLaxOther",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceLaxOtherOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceLaxOtherOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_lax_other: (
            EchoExtendedSequenceLaxOther | None
        ) = field(
            default=None,
            metadata={
                "name": "echoExtendedSequenceLaxOther",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoExtendedSequenceLaxOtherOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceLaxInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceLaxInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_lax: EchoExtendedSequenceLax = field(
            metadata={
                "name": "echoExtendedSequenceLax",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceLaxOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceLaxOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_lax: EchoExtendedSequenceLax | None = field(
            default=None,
            metadata={
                "name": "echoExtendedSequenceLax",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoExtendedSequenceLaxOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceSkipAnyInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceSkipAnyInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_skip_any: EchoExtendedSequenceSkipAny = field(
            metadata={
                "name": "echoExtendedSequenceSkipAny",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceSkipAnyOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceSkipAnyOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_skip_any: EchoExtendedSequenceSkipAny | None = (
            field(
                default=None,
                metadata={
                    "name": "echoExtendedSequenceSkipAny",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoExtendedSequenceSkipAnyOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceSkipOtherInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceSkipOtherInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_skip_other: EchoExtendedSequenceSkipOther = field(
            metadata={
                "name": "echoExtendedSequenceSkipOther",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceSkipOtherOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceSkipOtherOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_skip_other: (
            EchoExtendedSequenceSkipOther | None
        ) = field(
            default=None,
            metadata={
                "name": "echoExtendedSequenceSkipOther",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoExtendedSequenceSkipOtherOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceSkipInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceSkipInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_skip: EchoExtendedSequenceSkip = field(
            metadata={
                "name": "echoExtendedSequenceSkip",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceSkipOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceSkipOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_skip: EchoExtendedSequenceSkip | None = field(
            default=None,
            metadata={
                "name": "echoExtendedSequenceSkip",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoExtendedSequenceSkipOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceStrictAnyInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceStrictAnyInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_strict_any: EchoExtendedSequenceStrictAny = field(
            metadata={
                "name": "echoExtendedSequenceStrictAny",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceStrictAnyOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceStrictAnyOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_strict_any: (
            EchoExtendedSequenceStrictAny | None
        ) = field(
            default=None,
            metadata={
                "name": "echoExtendedSequenceStrictAny",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoExtendedSequenceStrictAnyOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceStrictOtherInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceStrictOtherInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_strict_other: EchoExtendedSequenceStrictOther = field(
            metadata={
                "name": "echoExtendedSequenceStrictOther",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceStrictOtherOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceStrictOtherOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_strict_other: (
            EchoExtendedSequenceStrictOther | None
        ) = field(
            default=None,
            metadata={
                "name": "echoExtendedSequenceStrictOther",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoExtendedSequenceStrictOtherOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceStrictInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceStrictInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_strict: EchoExtendedSequenceStrict = field(
            metadata={
                "name": "echoExtendedSequenceStrict",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoExtendedSequenceStrictOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoExtendedSequenceStrictOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_extended_sequence_strict: EchoExtendedSequenceStrict | None = (
            field(
                default=None,
                metadata={
                    "name": "echoExtendedSequenceStrict",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoExtendedSequenceStrictOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoExtendedSimpleContent:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoExtendedSimpleContent"
    input = PortTypeEchoExtendedSimpleContentInput
    output = PortTypeEchoExtendedSimpleContentOutput


class PortTypeEchoExtendedSimpleType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoExtendedSimpleType"
    input = PortTypeEchoExtendedSimpleTypeInput
    output = PortTypeEchoExtendedSimpleTypeOutput


class PortTypeEchoFloatAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoFloatAttribute"
    input = PortTypeEchoFloatAttributeInput
    output = PortTypeEchoFloatAttributeOutput


class PortTypeEchoFloatEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoFloatEnumerationType"
    input = PortTypeEchoFloatEnumerationTypeInput
    output = PortTypeEchoFloatEnumerationTypeOutput


class PortTypeEchoGdayAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGDayAttribute"
    input = PortTypeEchoGdayAttributeInput
    output = PortTypeEchoGdayAttributeOutput


class PortTypeEchoGmonthAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGMonthAttribute"
    input = PortTypeEchoGmonthAttributeInput
    output = PortTypeEchoGmonthAttributeOutput


class PortTypeEchoGmonthDayAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGMonthDayAttribute"
    input = PortTypeEchoGmonthDayAttributeInput
    output = PortTypeEchoGmonthDayAttributeOutput


class PortTypeEchoGyearAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGYearAttribute"
    input = PortTypeEchoGyearAttributeInput
    output = PortTypeEchoGyearAttributeOutput


class PortTypeEchoGyearMonthAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGYearMonthAttribute"
    input = PortTypeEchoGyearMonthAttributeInput
    output = PortTypeEchoGyearMonthAttributeOutput


class PortTypeEchoGlobalAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalAttribute"
    input = PortTypeEchoGlobalAttributeInput
    output = PortTypeEchoGlobalAttributeOutput


@dataclass(kw_only=True)
class PortTypeEchoGlobalAttributeSimpleTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalAttributeSimpleTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_attribute_simple_type: EchoGlobalAttributeSimpleType = field(
            metadata={
                "name": "echoGlobalAttributeSimpleType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalAttributeSimpleTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalAttributeSimpleTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_attribute_simple_type: (
            EchoGlobalAttributeSimpleType | None
        ) = field(
            default=None,
            metadata={
                "name": "echoGlobalAttributeSimpleType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoGlobalAttributeSimpleTypeOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoGlobalComplexType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalComplexType"
    input = PortTypeEchoGlobalComplexTypeInput
    output = PortTypeEchoGlobalComplexTypeOutput


@dataclass(kw_only=True)
class PortTypeEchoGlobalComplexTypeAbstractInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalComplexTypeAbstractInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_complex_type_abstract: EchoGlobalComplexTypeAbstract = field(
            metadata={
                "name": "echoGlobalComplexTypeAbstract",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalComplexTypeAbstractOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalComplexTypeAbstractOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_complex_type_abstract: (
            EchoGlobalComplexTypeAbstract | None
        ) = field(
            default=None,
            metadata={
                "name": "echoGlobalComplexTypeAbstract",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoGlobalComplexTypeAbstractOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoGlobalComplexTypeBlock:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalComplexTypeBlock"
    input = PortTypeEchoGlobalComplexTypeBlockInput
    output = PortTypeEchoGlobalComplexTypeBlockOutput


class PortTypeEchoGlobalComplexTypeEmptyExtension:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalComplexTypeEmptyExtension"
    input = PortTypeEchoGlobalComplexTypeEmptyExtensionInput
    output = PortTypeEchoGlobalComplexTypeEmptyExtensionOutput


class PortTypeEchoGlobalElementSimpleType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalElementSimpleType"
    input = PortTypeEchoGlobalElementSimpleTypeInput
    output = PortTypeEchoGlobalElementSimpleTypeOutput


class PortTypeEchoGlobalSimpleType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalSimpleType"
    input = PortTypeEchoGlobalSimpleTypeInput
    output = PortTypeEchoGlobalSimpleTypeOutput


class PortTypeEchoHexBinaryAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoHexBinaryAttribute"
    input = PortTypeEchoHexBinaryAttributeInput
    output = PortTypeEchoHexBinaryAttributeOutput


class PortTypeEchoId:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoId"
    input = PortTypeEchoIdInput
    output = PortTypeEchoIdOutput


class PortTypeEchoIntAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoIntAttribute"
    )
    input = PortTypeEchoIntAttributeInput
    output = PortTypeEchoIntAttributeOutput


class PortTypeEchoIntEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoIntEnumerationType"
    input = PortTypeEchoIntEnumerationTypeInput
    output = PortTypeEchoIntEnumerationTypeOutput


class PortTypeEchoIntegerAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoIntegerAttribute"
    input = PortTypeEchoIntegerAttributeInput
    output = PortTypeEchoIntegerAttributeOutput


class PortTypeEchoIntegerEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoIntegerEnumerationType"
    input = PortTypeEchoIntegerEnumerationTypeInput
    output = PortTypeEchoIntegerEnumerationTypeOutput


class PortTypeEchoLanguageAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoLanguageAttribute"
    input = PortTypeEchoLanguageAttributeInput
    output = PortTypeEchoLanguageAttributeOutput


class PortTypeEchoLanguageEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoLanguageEnumerationType"
    input = PortTypeEchoLanguageEnumerationTypeInput
    output = PortTypeEchoLanguageEnumerationTypeOutput


@dataclass(kw_only=True)
class PortTypeEchoLocalAttributeSimpleTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLocalAttributeSimpleTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_local_attribute_simple_type: EchoLocalAttributeSimpleType = field(
            metadata={
                "name": "echoLocalAttributeSimpleType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoLocalAttributeSimpleTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLocalAttributeSimpleTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_local_attribute_simple_type: (
            EchoLocalAttributeSimpleType | None
        ) = field(
            default=None,
            metadata={
                "name": "echoLocalAttributeSimpleType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoLocalAttributeSimpleTypeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoLocalElementComplexType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoLocalElementComplexType"
    input = PortTypeEchoLocalElementComplexTypeInput
    output = PortTypeEchoLocalElementComplexTypeOutput


@dataclass(kw_only=True)
class PortTypeEchoLocalElementSimpleTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLocalElementSimpleTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_local_element_simple_type: EchoLocalElementSimpleType = field(
            metadata={
                "name": "echoLocalElementSimpleType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoLocalElementSimpleTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoLocalElementSimpleTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_local_element_simple_type: EchoLocalElementSimpleType | None = (
            field(
                default=None,
                metadata={
                    "name": "echoLocalElementSimpleType",
                    "type": "Element",
                    "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
                },
            )
        )
        fault: PortTypeEchoLocalElementSimpleTypeOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoLongAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoLongAttribute"
    input = PortTypeEchoLongAttributeInput
    output = PortTypeEchoLongAttributeOutput


class PortTypeEchoLongEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoLongEnumerationType"
    input = PortTypeEchoLongEnumerationTypeInput
    output = PortTypeEchoLongEnumerationTypeOutput


class PortTypeEchoMaxOccurs1:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoMaxOccurs1"
    )
    input = PortTypeEchoMaxOccurs1Input
    output = PortTypeEchoMaxOccurs1Output


class PortTypeEchoMinOccurs1:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoMinOccurs1"
    )
    input = PortTypeEchoMinOccurs1Input
    output = PortTypeEchoMinOccurs1Output


class PortTypeEchoMixedComplexContent:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoMixedComplexContent"
    input = PortTypeEchoMixedComplexContentInput
    output = PortTypeEchoMixedComplexContentOutput


class PortTypeEchoMixedContentType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoMixedContentType"
    input = PortTypeEchoMixedContentTypeInput
    output = PortTypeEchoMixedContentTypeOutput


class PortTypeEchoNmtokenenumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNMTOKENEnumerationType"
    input = PortTypeEchoNmtokenenumerationTypeInput
    output = PortTypeEchoNmtokenenumerationTypeOutput


class PortTypeEchoNameAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNameAttribute"
    input = PortTypeEchoNameAttributeInput
    output = PortTypeEchoNameAttributeOutput


class PortTypeEchoNegativeIntegerAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNegativeIntegerAttribute"
    input = PortTypeEchoNegativeIntegerAttributeInput
    output = PortTypeEchoNegativeIntegerAttributeOutput


@dataclass(kw_only=True)
class PortTypeEchoNestedSequenceElementListInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNestedSequenceElementListInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nested_sequence_element_list: EchoNestedSequenceElementList = field(
            metadata={
                "name": "echoNestedSequenceElementList",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoNestedSequenceElementListOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoNestedSequenceElementListOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_nested_sequence_element_list: (
            EchoNestedSequenceElementList | None
        ) = field(
            default=None,
            metadata={
                "name": "echoNestedSequenceElementList",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoNestedSequenceElementListOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoNillableElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNillableElement"
    input = PortTypeEchoNillableElementInput
    output = PortTypeEchoNillableElementOutput


class PortTypeEchoNillableOptionalElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNillableOptionalElement"
    input = PortTypeEchoNillableOptionalElementInput
    output = PortTypeEchoNillableOptionalElementOutput


class PortTypeEchoNonNegativeIntegerAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNonNegativeIntegerAttribute"
    input = PortTypeEchoNonNegativeIntegerAttributeInput
    output = PortTypeEchoNonNegativeIntegerAttributeOutput


class PortTypeEchoNonNegativeIntegerEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNonNegativeIntegerEnumerationType"
    input = PortTypeEchoNonNegativeIntegerEnumerationTypeInput
    output = PortTypeEchoNonNegativeIntegerEnumerationTypeOutput


class PortTypeEchoNonPositiveIntegerAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNonPositiveIntegerAttribute"
    input = PortTypeEchoNonPositiveIntegerAttributeInput
    output = PortTypeEchoNonPositiveIntegerAttributeOutput


class PortTypeEchoNormalizedStringAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNormalizedStringAttribute"
    input = PortTypeEchoNormalizedStringAttributeInput
    output = PortTypeEchoNormalizedStringAttributeOutput


class PortTypeEchoNotMixed:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNotMixed"
    )
    input = PortTypeEchoNotMixedInput
    output = PortTypeEchoNotMixedOutput


class PortTypeEchoNotNillableElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNotNillableElement"
    input = PortTypeEchoNotNillableElementInput
    output = PortTypeEchoNotNillableElementOutput


class PortTypeEchoNullEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNullEnumerationType"
    input = PortTypeEchoNullEnumerationTypeInput
    output = PortTypeEchoNullEnumerationTypeOutput


class PortTypeEchoPositiveIntegerAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoPositiveIntegerAttribute"
    input = PortTypeEchoPositiveIntegerAttributeInput
    output = PortTypeEchoPositiveIntegerAttributeOutput


class PortTypeEchoPositiveIntegerEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoPositiveIntegerEnumerationType"
    input = PortTypeEchoPositiveIntegerEnumerationTypeInput
    output = PortTypeEchoPositiveIntegerEnumerationTypeOutput


class PortTypeEchoPrecisionDecimal:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoPrecisionDecimal"
    input = PortTypeEchoPrecisionDecimalInput
    output = PortTypeEchoPrecisionDecimalOutput


class PortTypeEchoSequenceAnyStrict:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSequenceAnyStrict"
    input = PortTypeEchoSequenceAnyStrictInput
    output = PortTypeEchoSequenceAnyStrictOutput


class PortTypeEchoSequenceChoice:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSequenceChoice"
    input = PortTypeEchoSequenceChoiceInput
    output = PortTypeEchoSequenceChoiceOutput


class PortTypeEchoSequenceElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSequenceElement"
    input = PortTypeEchoSequenceElementInput
    output = PortTypeEchoSequenceElementOutput


class PortTypeEchoSequenceMaxOccurs1:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSequenceMaxOccurs1"
    input = PortTypeEchoSequenceMaxOccurs1Input
    output = PortTypeEchoSequenceMaxOccurs1Output


class PortTypeEchoSequenceMaxOccursFinite:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSequenceMaxOccursFinite"
    input = PortTypeEchoSequenceMaxOccursFiniteInput
    output = PortTypeEchoSequenceMaxOccursFiniteOutput


class PortTypeEchoSequenceMaxOccursUnbounded:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSequenceMaxOccursUnbounded"
    input = PortTypeEchoSequenceMaxOccursUnboundedInput
    output = PortTypeEchoSequenceMaxOccursUnboundedOutput


class PortTypeEchoSequenceMinOccurs0:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSequenceMinOccurs0"
    input = PortTypeEchoSequenceMinOccurs0Input
    output = PortTypeEchoSequenceMinOccurs0Output


class PortTypeEchoSequenceMinOccurs0MaxOccursUnbounded:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSequenceMinOccurs0MaxOccursUnbounded"
    input = PortTypeEchoSequenceMinOccurs0MaxOccursUnboundedInput
    output = PortTypeEchoSequenceMinOccurs0MaxOccursUnboundedOutput


class PortTypeEchoSequenceMinOccurs1:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSequenceMinOccurs1"
    input = PortTypeEchoSequenceMinOccurs1Input
    output = PortTypeEchoSequenceMinOccurs1Output


class PortTypeEchoSequenceMinOccurs1MaxOccursUnbounded:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSequenceMinOccurs1MaxOccursUnbounded"
    input = PortTypeEchoSequenceMinOccurs1MaxOccursUnboundedInput
    output = PortTypeEchoSequenceMinOccurs1MaxOccursUnboundedOutput


class PortTypeEchoSequenceMinOccursFinite:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSequenceMinOccursFinite"
    input = PortTypeEchoSequenceMinOccursFiniteInput
    output = PortTypeEchoSequenceMinOccursFiniteOutput


class PortTypeEchoSequenceSequenceElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSequenceSequenceElement"
    input = PortTypeEchoSequenceSequenceElementInput
    output = PortTypeEchoSequenceSequenceElementOutput


class PortTypeEchoSequenceSingleRepeatedElement:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSequenceSingleRepeatedElement"
    input = PortTypeEchoSequenceSingleRepeatedElementInput
    output = PortTypeEchoSequenceSingleRepeatedElementOutput


class PortTypeEchoShortAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoShortAttribute"
    input = PortTypeEchoShortAttributeInput
    output = PortTypeEchoShortAttributeOutput


class PortTypeEchoShortEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoShortEnumerationType"
    input = PortTypeEchoShortEnumerationTypeInput
    output = PortTypeEchoShortEnumerationTypeOutput


class PortTypeEchoSimpleContentAnyAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSimpleContentAnyAttribute"
    input = PortTypeEchoSimpleContentAnyAttributeInput
    output = PortTypeEchoSimpleContentAnyAttributeOutput


class PortTypeEchoSimpleTypeAttributes:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSimpleTypeAttributes"
    input = PortTypeEchoSimpleTypeAttributesInput
    output = PortTypeEchoSimpleTypeAttributesOutput


class PortTypeEchoSimpleTypeEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSimpleTypeEnumerationType"
    input = PortTypeEchoSimpleTypeEnumerationTypeInput
    output = PortTypeEchoSimpleTypeEnumerationTypeOutput


class PortTypeEchoStringAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoStringAttribute"
    input = PortTypeEchoStringAttributeInput
    output = PortTypeEchoStringAttributeOutput


class PortTypeEchoStringEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoStringEnumerationType"
    input = PortTypeEchoStringEnumerationTypeInput
    output = PortTypeEchoStringEnumerationTypeOutput


class PortTypeEchoSubstitutionGroup:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoSubstitutionGroup"
    input = PortTypeEchoSubstitutionGroupInput
    output = PortTypeEchoSubstitutionGroupOutput


class PortTypeEchoTimeAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoTimeAttribute"
    input = PortTypeEchoTimeAttributeInput
    output = PortTypeEchoTimeAttributeOutput


class PortTypeEchoTokenAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoTokenAttribute"
    input = PortTypeEchoTokenAttributeInput
    output = PortTypeEchoTokenAttributeOutput


class PortTypeEchoTokenEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoTokenEnumerationType"
    input = PortTypeEchoTokenEnumerationTypeInput
    output = PortTypeEchoTokenEnumerationTypeOutput


@dataclass(kw_only=True)
class PortTypeEchoTypeSubstitutionUsingXsiTypeInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoTypeSubstitutionUsingXsiTypeInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_type_substitution_using_xsi_type: EchoTypeSubstitutionUsingXsiType = field(
            metadata={
                "name": "echoTypeSubstitutionUsingXsiType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoTypeSubstitutionUsingXsiTypeOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoTypeSubstitutionUsingXsiTypeOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_type_substitution_using_xsi_type: (
            EchoTypeSubstitutionUsingXsiType | None
        ) = field(
            default=None,
            metadata={
                "name": "echoTypeSubstitutionUsingXsiType",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: (
            PortTypeEchoTypeSubstitutionUsingXsiTypeOutput.Body.Fault | None
        ) = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoUnique:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = (
        "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnique"
    )
    input = PortTypeEchoUniqueInput
    output = PortTypeEchoUniqueOutput


class PortTypeEchoUnsignedByteAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnsignedByteAttribute"
    input = PortTypeEchoUnsignedByteAttributeInput
    output = PortTypeEchoUnsignedByteAttributeOutput


class PortTypeEchoUnsignedIntAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnsignedIntAttribute"
    input = PortTypeEchoUnsignedIntAttributeInput
    output = PortTypeEchoUnsignedIntAttributeOutput


class PortTypeEchoUnsignedIntEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnsignedIntEnumerationType"
    input = PortTypeEchoUnsignedIntEnumerationTypeInput
    output = PortTypeEchoUnsignedIntEnumerationTypeOutput


class PortTypeEchoUnsignedLongAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnsignedLongAttribute"
    input = PortTypeEchoUnsignedLongAttributeInput
    output = PortTypeEchoUnsignedLongAttributeOutput


class PortTypeEchoUnsignedLongEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnsignedLongEnumerationType"
    input = PortTypeEchoUnsignedLongEnumerationTypeInput
    output = PortTypeEchoUnsignedLongEnumerationTypeOutput


class PortTypeEchoUnsignedShortAttribute:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnsignedShortAttribute"
    input = PortTypeEchoUnsignedShortAttributeInput
    output = PortTypeEchoUnsignedShortAttributeOutput


class PortTypeEchoUnsignedShortEnumerationType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoUnsignedShortEnumerationType"
    input = PortTypeEchoUnsignedShortEnumerationTypeInput
    output = PortTypeEchoUnsignedShortEnumerationTypeOutput


@dataclass(kw_only=True)
class EchoGlobalElementAbstract:
    class Meta:
        name = "echoGlobalElementAbstract"
        namespace = "http://www.w3.org/2002/ws/databinding/examples/6/09/"

    global_element_abstract: GlobalElementAbstract = field(
        metadata={
            "name": "globalElementAbstract",
            "type": "Element",
        }
    )


class PortTypeEchoComplexTypeAttributeExtension:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoComplexTypeAttributeExtension"
    input = PortTypeEchoComplexTypeAttributeExtensionInput
    output = PortTypeEchoComplexTypeAttributeExtensionOutput


class PortTypeEchoComplexTypeSequenceChoice:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoComplexTypeSequenceChoice"
    input = PortTypeEchoComplexTypeSequenceChoiceInput
    output = PortTypeEchoComplexTypeSequenceChoiceOutput


class PortTypeEchoComplexTypeSequenceExtension:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoComplexTypeSequenceExtension"
    input = PortTypeEchoComplexTypeSequenceExtensionInput
    output = PortTypeEchoComplexTypeSequenceExtensionOutput


class PortTypeEchoElementReference:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementReference"
    input = PortTypeEchoElementReferenceInput
    output = PortTypeEchoElementReferenceOutput


class PortTypeEchoElementTypeReference:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoElementTypeReference"
    input = PortTypeEchoElementTypeReferenceInput
    output = PortTypeEchoElementTypeReferenceOutput


class PortTypeEchoExtendedSequenceLax:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoExtendedSequenceLax"
    input = PortTypeEchoExtendedSequenceLaxInput
    output = PortTypeEchoExtendedSequenceLaxOutput


class PortTypeEchoExtendedSequenceLaxAny:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoExtendedSequenceLaxAny"
    input = PortTypeEchoExtendedSequenceLaxAnyInput
    output = PortTypeEchoExtendedSequenceLaxAnyOutput


class PortTypeEchoExtendedSequenceLaxOther:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoExtendedSequenceLaxOther"
    input = PortTypeEchoExtendedSequenceLaxOtherInput
    output = PortTypeEchoExtendedSequenceLaxOtherOutput


class PortTypeEchoExtendedSequenceSkip:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoExtendedSequenceSkip"
    input = PortTypeEchoExtendedSequenceSkipInput
    output = PortTypeEchoExtendedSequenceSkipOutput


class PortTypeEchoExtendedSequenceSkipAny:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoExtendedSequenceSkipAny"
    input = PortTypeEchoExtendedSequenceSkipAnyInput
    output = PortTypeEchoExtendedSequenceSkipAnyOutput


class PortTypeEchoExtendedSequenceSkipOther:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoExtendedSequenceSkipOther"
    input = PortTypeEchoExtendedSequenceSkipOtherInput
    output = PortTypeEchoExtendedSequenceSkipOtherOutput


class PortTypeEchoExtendedSequenceStrict:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoExtendedSequenceStrict"
    input = PortTypeEchoExtendedSequenceStrictInput
    output = PortTypeEchoExtendedSequenceStrictOutput


class PortTypeEchoExtendedSequenceStrictAny:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoExtendedSequenceStrictAny"
    input = PortTypeEchoExtendedSequenceStrictAnyInput
    output = PortTypeEchoExtendedSequenceStrictAnyOutput


class PortTypeEchoExtendedSequenceStrictOther:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoExtendedSequenceStrictOther"
    input = PortTypeEchoExtendedSequenceStrictOtherInput
    output = PortTypeEchoExtendedSequenceStrictOtherOutput


class PortTypeEchoGlobalAttributeSimpleType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalAttributeSimpleType"
    input = PortTypeEchoGlobalAttributeSimpleTypeInput
    output = PortTypeEchoGlobalAttributeSimpleTypeOutput


class PortTypeEchoGlobalComplexTypeAbstract:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalComplexTypeAbstract"
    input = PortTypeEchoGlobalComplexTypeAbstractInput
    output = PortTypeEchoGlobalComplexTypeAbstractOutput


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementAbstractInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementAbstractInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_abstract: EchoGlobalElementAbstract = field(
            metadata={
                "name": "echoGlobalElementAbstract",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            }
        )


@dataclass(kw_only=True)
class PortTypeEchoGlobalElementAbstractOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    body: PortTypeEchoGlobalElementAbstractOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        echo_global_element_abstract: EchoGlobalElementAbstract | None = field(
            default=None,
            metadata={
                "name": "echoGlobalElementAbstract",
                "type": "Element",
                "namespace": "http://www.w3.org/2002/ws/databinding/examples/6/09/",
            },
        )
        fault: PortTypeEchoGlobalElementAbstractOutput.Body.Fault | None = (
            field(
                default=None,
                metadata={
                    "name": "Fault",
                    "type": "Element",
                },
            )
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )


class PortTypeEchoLocalAttributeSimpleType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoLocalAttributeSimpleType"
    input = PortTypeEchoLocalAttributeSimpleTypeInput
    output = PortTypeEchoLocalAttributeSimpleTypeOutput


class PortTypeEchoLocalElementSimpleType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoLocalElementSimpleType"
    input = PortTypeEchoLocalElementSimpleTypeInput
    output = PortTypeEchoLocalElementSimpleTypeOutput


class PortTypeEchoNestedSequenceElementList:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoNestedSequenceElementList"
    input = PortTypeEchoNestedSequenceElementListInput
    output = PortTypeEchoNestedSequenceElementListOutput


class PortTypeEchoTypeSubstitutionUsingXsiType:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoTypeSubstitutionUsingXsiType"
    input = PortTypeEchoTypeSubstitutionUsingXsiTypeInput
    output = PortTypeEchoTypeSubstitutionUsingXsiTypeOutput


class PortTypeEchoGlobalElementAbstract:
    style = "document"
    location = "http://localhost/SoapPort"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "http://www.w3.org/2002/ws/databinding/examples/6/09/#echoGlobalElementAbstract"
    input = PortTypeEchoGlobalElementAbstractInput
    output = PortTypeEchoGlobalElementAbstractOutput
