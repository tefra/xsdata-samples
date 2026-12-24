from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate, XmlDateTime, XmlTime

from ubl.models.common.bdndr_ccts_cct_schema_module_1_1 import (
    AmountType as BdndrCctsCctSchemaModule11AmountType,
)
from ubl.models.common.bdndr_ccts_cct_schema_module_1_1 import (
    BinaryObjectType as BdndrCctsCctSchemaModule11BinaryObjectType,
)
from ubl.models.common.bdndr_ccts_cct_schema_module_1_1 import (
    CodeType as BdndrCctsCctSchemaModule11CodeType,
)
from ubl.models.common.bdndr_ccts_cct_schema_module_1_1 import (
    IdentifierType as BdndrCctsCctSchemaModule11IdentifierType,
)
from ubl.models.common.bdndr_ccts_cct_schema_module_1_1 import (
    MeasureType as BdndrCctsCctSchemaModule11MeasureType,
)
from ubl.models.common.bdndr_ccts_cct_schema_module_1_1 import (
    NumericType as BdndrCctsCctSchemaModule11NumericType,
)
from ubl.models.common.bdndr_ccts_cct_schema_module_1_1 import (
    QuantityType as BdndrCctsCctSchemaModule11QuantityType,
)
from ubl.models.common.bdndr_ccts_cct_schema_module_1_1 import (
    TextType as BdndrCctsCctSchemaModule11TextType,
)

__NAMESPACE__ = (
    "urn:oasis:names:specification:bdndr:schema:xsd:UnqualifiedDataTypes-1"
)


@dataclass(frozen=True, kw_only=True)
class DateTimeType:
    value: XmlDateTime = field()


@dataclass(frozen=True, kw_only=True)
class DateType:
    value: XmlDate = field()


@dataclass(frozen=True, kw_only=True)
class IndicatorType:
    value: bool = field()


@dataclass(frozen=True, kw_only=True)
class TimeType:
    value: XmlTime = field()


@dataclass(frozen=True, kw_only=True)
class AmountType(BdndrCctsCctSchemaModule11AmountType):
    currency_id: str = field(
        metadata={
            "name": "currencyID",
            "type": "Attribute",
        }
    )


@dataclass(frozen=True, kw_only=True)
class BinaryObjectType(BdndrCctsCctSchemaModule11BinaryObjectType):
    mime_code: str = field(
        metadata={
            "name": "mimeCode",
            "type": "Attribute",
        }
    )


@dataclass(frozen=True, kw_only=True)
class CodeType(BdndrCctsCctSchemaModule11CodeType):
    pass


@dataclass(frozen=True, kw_only=True)
class GraphicType(BdndrCctsCctSchemaModule11BinaryObjectType):
    mime_code: str = field(
        metadata={
            "name": "mimeCode",
            "type": "Attribute",
        }
    )


@dataclass(frozen=True, kw_only=True)
class IdentifierType(BdndrCctsCctSchemaModule11IdentifierType):
    pass


@dataclass(frozen=True, kw_only=True)
class MeasureType(BdndrCctsCctSchemaModule11MeasureType):
    unit_code: str = field(
        metadata={
            "name": "unitCode",
            "type": "Attribute",
        }
    )


@dataclass(frozen=True, kw_only=True)
class NameType(BdndrCctsCctSchemaModule11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class NumericType(BdndrCctsCctSchemaModule11NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class PercentType(BdndrCctsCctSchemaModule11NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class PictureType(BdndrCctsCctSchemaModule11BinaryObjectType):
    mime_code: str = field(
        metadata={
            "name": "mimeCode",
            "type": "Attribute",
        }
    )


@dataclass(frozen=True, kw_only=True)
class QuantityType(BdndrCctsCctSchemaModule11QuantityType):
    pass


@dataclass(frozen=True, kw_only=True)
class RateType(BdndrCctsCctSchemaModule11NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class SoundType(BdndrCctsCctSchemaModule11BinaryObjectType):
    mime_code: str = field(
        metadata={
            "name": "mimeCode",
            "type": "Attribute",
        }
    )


@dataclass(frozen=True, kw_only=True)
class TextType(BdndrCctsCctSchemaModule11TextType):
    pass


@dataclass(frozen=True, kw_only=True)
class ValueType(BdndrCctsCctSchemaModule11NumericType):
    pass


@dataclass(frozen=True, kw_only=True)
class VideoType(BdndrCctsCctSchemaModule11BinaryObjectType):
    mime_code: str = field(
        metadata={
            "name": "mimeCode",
            "type": "Attribute",
        }
    )
