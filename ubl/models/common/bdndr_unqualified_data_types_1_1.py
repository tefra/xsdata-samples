from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate, XmlDateTime, XmlTime

from .bdndr_ccts_cct_schema_module_1_1 import (
    AmountType as BdndrCctsCctSchemaModule11AmountType,
)
from .bdndr_ccts_cct_schema_module_1_1 import (
    BinaryObjectType as BdndrCctsCctSchemaModule11BinaryObjectType,
)
from .bdndr_ccts_cct_schema_module_1_1 import (
    CodeType as BdndrCctsCctSchemaModule11CodeType,
)
from .bdndr_ccts_cct_schema_module_1_1 import (
    IdentifierType as BdndrCctsCctSchemaModule11IdentifierType,
)
from .bdndr_ccts_cct_schema_module_1_1 import (
    MeasureType as BdndrCctsCctSchemaModule11MeasureType,
)
from .bdndr_ccts_cct_schema_module_1_1 import (
    NumericType as BdndrCctsCctSchemaModule11NumericType,
)
from .bdndr_ccts_cct_schema_module_1_1 import (
    QuantityType as BdndrCctsCctSchemaModule11QuantityType,
)
from .bdndr_ccts_cct_schema_module_1_1 import (
    TextType as BdndrCctsCctSchemaModule11TextType,
)

__NAMESPACE__ = (
    "urn:oasis:names:specification:bdndr:schema:xsd:UnqualifiedDataTypes-1"
)


@dataclass(frozen=True, kw_only=True)
class DateTimeType:
    """
    - UniqueID: BDNDRUDT000008
    - CategoryCode: UDT
    - DictionaryEntryName: Date Time. Type
    - VersionID: 1.0
    - Definition: A particular point in the progression of time, together
      with relevant supplementary information.
    - RepresentationTermName: Date Time
    - PrimitiveType: string
    - UsageRule: Can be used for a date and/or time.
    """

    value: XmlDateTime = field()


@dataclass(frozen=True, kw_only=True)
class DateType:
    """
    - UniqueID: BDNDRUDT000009
    - CategoryCode: UDT
    - DictionaryEntryName: Date. Type
    - VersionID: 1.0
    - Definition: One calendar day according the Gregorian calendar.
    - RepresentationTermName: Date
    - PrimitiveType: string
    """

    value: XmlDate = field()


@dataclass(frozen=True, kw_only=True)
class IndicatorType:
    """
    - UniqueID: BDNDRUDT0000012
    - CategoryCode: UDT
    - DictionaryEntryName: Indicator. Type
    - VersionID: 1.0
    - Definition: A list of two mutually exclusive Boolean values that
      express the only possible states of a property.
    - RepresentationTermName: Indicator
    - PrimitiveType: string
    """

    value: bool = field()


@dataclass(frozen=True, kw_only=True)
class TimeType:
    """
    - UniqueID: BDNDRUDT0000010
    - CategoryCode: UDT
    - DictionaryEntryName: Time. Type
    - VersionID: 1.0
    - Definition: An instance of time that occurs every day.
    - RepresentationTermName: Time
    - PrimitiveType: string
    """

    value: XmlTime = field()


@dataclass(frozen=True, kw_only=True)
class AmountType(BdndrCctsCctSchemaModule11AmountType):
    """
    - UniqueID: BDNDRUDT000001
    - CategoryCode: UDT
    - DictionaryEntryName: Amount. Type
    - VersionID: 1.0
    - Definition: A number of monetary units specified using a given unit
      of currency.
    - RepresentationTermName: Amount

    Parameters
    ----------
    currency_id
        - UniqueID: UNDT000001-SC2
        - CategoryCode: SC
        - DictionaryEntryName: Amount. Currency. Identifier
        - Definition: The currency of the amount.
        - ObjectClass: Amount Currency
        - PropertyTermName: Identification
        - RepresentationTermName: Identifier
        - PrimitiveType: string
        - UsageRule: Reference UNECE Rec 9, using 3-letter alphabetic codes.
    """

    currency_id: str = field(
        metadata={
            "name": "currencyID",
            "type": "Attribute",
        }
    )


@dataclass(frozen=True, kw_only=True)
class BinaryObjectType(BdndrCctsCctSchemaModule11BinaryObjectType):
    """
    - UniqueID: BDNDRUDT000002
    - CategoryCode: UDT
    - DictionaryEntryName: Binary Object. Type
    - VersionID: 1.0
    - Definition: A set of finite-length sequences of binary octets.
    - RepresentationTermName: Binary Object
    - PrimitiveType: binary

    Parameters
    ----------
    mime_code
        - UniqueID: UNDT000002-SC3
        - CategoryCode: SC
        - DictionaryEntryName: Binary Object. Mime. Code
        - Definition: The mime type of the binary object.
        - ObjectClass: Binary Object
        - PropertyTermName: Mime
        - RepresentationTermName: Code
        - PrimitiveType: string
    """

    mime_code: str = field(
        metadata={
            "name": "mimeCode",
            "type": "Attribute",
        }
    )


@dataclass(frozen=True, kw_only=True)
class CodeType(BdndrCctsCctSchemaModule11CodeType):
    """
    - UniqueID: BDNDRUDT000007
    - CategoryCode: UDT
    - DictionaryEntryName: Code. Type
    - VersionID: 1.0
    - Definition: A character string (letters, figures, or symbols) that
      for brevity and/or language independence may be used to represent or
      replace a definitive value or text of an attribute, together with
      relevant supplementary information.
    - RepresentationTermName: Code
    - PrimitiveType: string
    - UsageRule: Other supplementary components in the CCT are captured as
      part of the token and name for the schema module containing the code
      list and thus, are not declared as attributes.
    """


@dataclass(frozen=True, kw_only=True)
class GraphicType(BdndrCctsCctSchemaModule11BinaryObjectType):
    """
    - UniqueID: BDNDRUDT000003
    - CategoryCode: UDT
    - DictionaryEntryName: Graphic. Type
    - VersionID: 1.0
    - Definition: A diagram, graph, mathematical curve, or similar
      representation.
    - RepresentationTermName: Graphic
    - PrimitiveType: binary

    Parameters
    ----------
    mime_code
        - UniqueID: UNDT000003-SC3
        - CategoryCode: SC
        - DictionaryEntryName: Graphic. Mime. Code
        - Definition: The mime type of the graphic object.
        - ObjectClass: Graphic
        - PropertyTermName: Mime
        - RepresentationTermName: Code
        - PrimitiveType: normalizedString
    """

    mime_code: str = field(
        metadata={
            "name": "mimeCode",
            "type": "Attribute",
        }
    )


@dataclass(frozen=True, kw_only=True)
class IdentifierType(BdndrCctsCctSchemaModule11IdentifierType):
    """
    - UniqueID: BDNDRUDT0000011
    - CategoryCode: UDT
    - DictionaryEntryName: Identifier. Type
    - VersionID: 1.0
    - Definition: A character string to identify and uniquely distinguish
      one instance of an object in an identification scheme from all other
      objects in the same scheme, together with relevant supplementary
      information.
    - RepresentationTermName: Identifier
    - PrimitiveType: string
    - UsageRule: Other supplementary components in the CCT are captured as
      part of the token and name for the schema module containing the
      identifier list and thus, are not declared as attributes.
    """


@dataclass(frozen=True, kw_only=True)
class MeasureType(BdndrCctsCctSchemaModule11MeasureType):
    """
    - UniqueID: BDNDRUDT0000013
    - CategoryCode: UDT
    - DictionaryEntryName: Measure. Type
    - VersionID: 1.0
    - Definition: A numeric value determined by measuring an object using a
      specified unit of measure.
    - RepresentationTermName: Measure
    - PropertyTermName: Type
    - PrimitiveType: decimal

    Parameters
    ----------
    unit_code
        - UniqueID: UNDT000013-SC2
        - CategoryCode: SC
        - DictionaryEntryName: Measure. Unit. Code
        - Definition: The type of unit of measure.
        - ObjectClass: Measure Unit
        - PropertyTermName: Code
        - RepresentationTermName: Code
        - PrimitiveType: normalizedString
        - UsageRule: Reference UNECE Rec. 20 and X12 355
    """

    unit_code: str = field(
        metadata={
            "name": "unitCode",
            "type": "Attribute",
        }
    )


@dataclass(frozen=True, kw_only=True)
class NameType(BdndrCctsCctSchemaModule11TextType):
    """
    - UniqueID: BDNDRUDT0000020
    - CategoryCode: UDT
    - DictionaryEntryName: Name. Type
    - VersionID: 1.0
    - Definition: A character string that constitutes the distinctive
      designation of a person, place, thing or concept.
    - RepresentationTermName: Name
    - PrimitiveType: string
    """


@dataclass(frozen=True, kw_only=True)
class NumericType(BdndrCctsCctSchemaModule11NumericType):
    """
    - UniqueID: BDNDRUDT0000014
    - CategoryCode: UDT
    - DictionaryEntryName: Numeric. Type
    - VersionID: 1.0
    - Definition: Numeric information that is assigned or is determined by
      calculation, counting, or sequencing. It does not require a unit of
      quantity or unit of measure.
    - RepresentationTermName: Numeric
    - PrimitiveType: string
    """


@dataclass(frozen=True, kw_only=True)
class PercentType(BdndrCctsCctSchemaModule11NumericType):
    """
    - UniqueID: BDNDRUDT0000016
    - CategoryCode: UDT
    - VersionID: 1.0
    - DictionaryEntryName: Percent. Type
    - Definition: Numeric information that is assigned or is determined by
      calculation, counting, or sequencing and is expressed as a
      percentage. It does not require a unit of quantity or unit of
      measure.
    - RepresentationTermName: Percent
    - PrimitiveType: string
    """


@dataclass(frozen=True, kw_only=True)
class PictureType(BdndrCctsCctSchemaModule11BinaryObjectType):
    """
    - UniqueID: BDNDRUDT000004
    - CategoryCode: UDT
    - DictionaryEntryName: Picture. Type
    - VersionID: 1.0
    - Definition: A diagram, graph, mathematical curve, or similar
      representation.
    - RepresentationTermName: Picture
    - PrimitiveType: binary

    Parameters
    ----------
    mime_code
        - UniqueID: UNDT000004-SC3
        - CategoryCode: SC
        - DictionaryEntryName: Picture. Mime. Code
        - Definition: The mime type of the picture object.
        - ObjectClass: Picture
        - PropertyTermName: Mime
        - RepresentationTermName: Code
        - PrimitiveType: normalizedString
    """

    mime_code: str = field(
        metadata={
            "name": "mimeCode",
            "type": "Attribute",
        }
    )


@dataclass(frozen=True, kw_only=True)
class QuantityType(BdndrCctsCctSchemaModule11QuantityType):
    """
    - UniqueID: BDNDRUDT0000018
    - CategoryCode: UDT
    - DictionaryEntryName: Quantity. Type
    - VersionID: 1.0
    - Definition: A counted number of non-monetary units, possibly
      including a fractional part.
    - RepresentationTermName: Quantity
    - PrimitiveType: decimal
    """


@dataclass(frozen=True, kw_only=True)
class RateType(BdndrCctsCctSchemaModule11NumericType):
    """
    - UniqueID: BDNDRUDT0000017
    - CategoryCode: UDT
    - VersionID: 1.0
    - DictionaryEntryName: Rate. Type
    - Definition: A numeric expression of a rate that is assigned or is
      determined by calculation, counting, or sequencing. It does not
      require a unit of quantity or unit of measure.
    - RepresentationTermName: Rate
    - PrimitiveType: string
    """


@dataclass(frozen=True, kw_only=True)
class SoundType(BdndrCctsCctSchemaModule11BinaryObjectType):
    """
    - UniqueID: BDNDRUDT000005
    - CategoryCode: UDT
    - DictionaryEntryName: Sound. Type
    - VersionID: 1.0
    - Definition: An audio representation.
    - RepresentationTermName: Sound
    - PrimitiveType: binary

    Parameters
    ----------
    mime_code
        - UniqueID: UNDT000005-SC3
        - CategoryCode: SC
        - DictionaryEntryName: Sound. Mime. Code
        - Definition: The mime type of the sound object.
        - ObjectClass: Sound
        - PropertyTermName: Mime
        - RepresentationTermName: Code
        - PrimitiveType: normalizedString
    """

    mime_code: str = field(
        metadata={
            "name": "mimeCode",
            "type": "Attribute",
        }
    )


@dataclass(frozen=True, kw_only=True)
class TextType(BdndrCctsCctSchemaModule11TextType):
    """
    - UniqueID: BDNDRUDT0000019
    - CategoryCode: UDT
    - DictionaryEntryName: Text. Type
    - VersionID: 1.0
    - Definition: A character string (i.e. a finite set of characters),
      generally in the form of words of a language.
    - RepresentationTermName: Text
    - PrimitiveType: string
    """


@dataclass(frozen=True, kw_only=True)
class ValueType(BdndrCctsCctSchemaModule11NumericType):
    """
    - UniqueID: BDNDRUDT0000015
    - CategoryCode: UDT
    - VersionID: 1.0
    - DictionaryEntryName: Value. Type
    - Definition: Numeric information that is assigned or is determined by
      calculation, counting, or sequencing. It does not require a unit of
      quantity or unit of measure.
    - RepresentationTermName: Value
    - PrimitiveType: string
    """


@dataclass(frozen=True, kw_only=True)
class VideoType(BdndrCctsCctSchemaModule11BinaryObjectType):
    """
    - UniqueID: BDNDRUDT000006
    - CategoryCode: UDT
    - DictionaryEntryName: Video. Type
    - VersionID: 1.0
    - Definition: A video representation.
    - RepresentationTermName: Video
    - PrimitiveType: binary

    Parameters
    ----------
    mime_code
        - UniqueID: UNDT000006-SC3
        - CategoryCode: SC
        - DictionaryEntryName: Video. Mime. Code
        - Definition: The mime type of the video object.
        - ObjectClass: Video
        - PropertyTermName: Mime
        - RepresentationTermName: Code
        - PrimitiveType: normalizedString
    """

    mime_code: str = field(
        metadata={
            "name": "mimeCode",
            "type": "Attribute",
        }
    )
