from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.blob import Blob
from ooxml.models.bool_mod import Bool
from ooxml.models.bstr import Bstr
from ooxml.models.clsid import Clsid
from ooxml.models.cy import Cy
from ooxml.models.date import Date
from ooxml.models.decimal import DecimalType
from ooxml.models.empty import Empty
from ooxml.models.error import Error
from ooxml.models.filetime import Filetime
from ooxml.models.i1 import I1
from ooxml.models.i2 import I2
from ooxml.models.i4 import I4
from ooxml.models.i8 import I8
from ooxml.models.int_mod import Int
from ooxml.models.lpstr import Lpstr
from ooxml.models.lpwstr import Lpwstr
from ooxml.models.null import Null
from ooxml.models.oblob import Oblob
from ooxml.models.ostorage import Ostorage
from ooxml.models.ostream import Ostream
from ooxml.models.r4 import R4
from ooxml.models.r8 import R8
from ooxml.models.st_array_base_type import StArrayBaseType
from ooxml.models.st_vector_base_type import StVectorBaseType
from ooxml.models.storage import Storage
from ooxml.models.stream import Stream
from ooxml.models.ui1 import Ui1
from ooxml.models.ui2 import Ui2
from ooxml.models.ui4 import Ui4
from ooxml.models.ui8 import Ui8
from ooxml.models.uint import Uint
from ooxml.models.vstream import Vstream

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
)


@dataclass(kw_only=True)
class CtArray:
    class Meta:
        name = "CT_Array"

    choice: list[
        Variant
        | I1
        | I2
        | I4
        | Int
        | Ui1
        | Ui2
        | Ui4
        | Uint
        | R4
        | R8
        | DecimalType
        | Bstr
        | Date
        | Bool
        | Error
        | Cy
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "variant",
                    "type": ForwardRef("Variant"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "i1",
                    "type": I1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "i2",
                    "type": I2,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "i4",
                    "type": I4,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "int",
                    "type": Int,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "ui1",
                    "type": Ui1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "ui2",
                    "type": Ui2,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "ui4",
                    "type": Ui4,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "uint",
                    "type": Uint,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "r4",
                    "type": R4,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "r8",
                    "type": R8,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "decimal",
                    "type": DecimalType,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "bstr",
                    "type": Bstr,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "date",
                    "type": Date,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "bool",
                    "type": Bool,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "error",
                    "type": Error,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "cy",
                    "type": Cy,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
            ),
            "min_occurs": 1,
        },
    )
    l_bounds: int = field(
        metadata={
            "name": "lBounds",
            "type": "Attribute",
        }
    )
    u_bounds: int = field(
        metadata={
            "name": "uBounds",
            "type": "Attribute",
        }
    )
    base_type: StArrayBaseType = field(
        metadata={
            "name": "baseType",
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class CtVector:
    class Meta:
        name = "CT_Vector"

    choice: list[
        Variant
        | I1
        | I2
        | I4
        | I8
        | Ui1
        | Ui2
        | Ui4
        | Ui8
        | R4
        | R8
        | Lpstr
        | Lpwstr
        | Bstr
        | Date
        | Filetime
        | Bool
        | Cy
        | Error
        | Clsid
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "variant",
                    "type": ForwardRef("Variant"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "i1",
                    "type": I1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "i2",
                    "type": I2,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "i4",
                    "type": I4,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "i8",
                    "type": I8,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "ui1",
                    "type": Ui1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "ui2",
                    "type": Ui2,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "ui4",
                    "type": Ui4,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "ui8",
                    "type": Ui8,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "r4",
                    "type": R4,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "r8",
                    "type": R8,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "lpstr",
                    "type": Lpstr,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "lpwstr",
                    "type": Lpwstr,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "bstr",
                    "type": Bstr,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "date",
                    "type": Date,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "filetime",
                    "type": Filetime,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "bool",
                    "type": Bool,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "cy",
                    "type": Cy,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "error",
                    "type": Error,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "clsid",
                    "type": Clsid,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
            ),
            "min_occurs": 1,
        },
    )
    base_type: StVectorBaseType = field(
        metadata={
            "name": "baseType",
            "type": "Attribute",
        }
    )
    size: int = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class Array(CtArray):
    class Meta:
        name = "array"
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"


@dataclass(kw_only=True)
class Vector(CtVector):
    class Meta:
        name = "vector"
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"


@dataclass(kw_only=True)
class CtVariant:
    class Meta:
        name = "CT_Variant"

    choice: (
        Variant
        | Vector
        | Array
        | Blob
        | Oblob
        | Empty
        | Null
        | I1
        | I2
        | I4
        | I8
        | Int
        | Ui1
        | Ui2
        | Ui4
        | Ui8
        | Uint
        | R4
        | R8
        | DecimalType
        | Lpstr
        | Lpwstr
        | Bstr
        | Date
        | Filetime
        | Bool
        | Cy
        | Error
        | Stream
        | Ostream
        | Storage
        | Ostorage
        | Vstream
        | Clsid
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "variant",
                    "type": ForwardRef("Variant"),
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "vector",
                    "type": Vector,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "array",
                    "type": Array,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "blob",
                    "type": Blob,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "oblob",
                    "type": Oblob,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "empty",
                    "type": Empty,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "null",
                    "type": Null,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "i1",
                    "type": I1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "i2",
                    "type": I2,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "i4",
                    "type": I4,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "i8",
                    "type": I8,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "int",
                    "type": Int,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "ui1",
                    "type": Ui1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "ui2",
                    "type": Ui2,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "ui4",
                    "type": Ui4,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "ui8",
                    "type": Ui8,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "uint",
                    "type": Uint,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "r4",
                    "type": R4,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "r8",
                    "type": R8,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "decimal",
                    "type": DecimalType,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "lpstr",
                    "type": Lpstr,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "lpwstr",
                    "type": Lpwstr,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "bstr",
                    "type": Bstr,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "date",
                    "type": Date,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "filetime",
                    "type": Filetime,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "bool",
                    "type": Bool,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "cy",
                    "type": Cy,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "error",
                    "type": Error,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "stream",
                    "type": Stream,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "ostream",
                    "type": Ostream,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "storage",
                    "type": Storage,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "ostorage",
                    "type": Ostorage,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "vstream",
                    "type": Vstream,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
                {
                    "name": "clsid",
                    "type": Clsid,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
                },
            ),
        }
    )


@dataclass(kw_only=True)
class Variant(CtVariant):
    class Meta:
        name = "variant"
        namespace = "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
