from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_1 import CtColor1
from ooxml.models.ct_tlanim_variant_boolean_val import (
    CtTlanimVariantBooleanVal,
)
from ooxml.models.ct_tlanim_variant_float_val import CtTlanimVariantFloatVal
from ooxml.models.ct_tlanim_variant_integer_val import (
    CtTlanimVariantIntegerVal,
)
from ooxml.models.ct_tlanim_variant_string_val import CtTlanimVariantStringVal

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTlanimVariant:
    class Meta:
        name = "CT_TLAnimVariant"

    choice: (
        CtTlanimVariantBooleanVal
        | CtTlanimVariantIntegerVal
        | CtTlanimVariantFloatVal
        | CtTlanimVariantStringVal
        | CtColor1
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "boolVal",
                    "type": CtTlanimVariantBooleanVal,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "intVal",
                    "type": CtTlanimVariantIntegerVal,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "fltVal",
                    "type": CtTlanimVariantFloatVal,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "strVal",
                    "type": CtTlanimVariantStringVal,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "clrVal",
                    "type": CtColor1,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
        }
    )
