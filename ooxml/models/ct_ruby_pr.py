from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_hps_measure import CtHpsMeasure
from ooxml.models.ct_lang import CtLang
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_ruby_align import CtRubyAlign

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtRubyPr:
    class Meta:
        name = "CT_RubyPr"

    ruby_align: CtRubyAlign = field(
        metadata={
            "name": "rubyAlign",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    hps: CtHpsMeasure = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    hps_raise: CtHpsMeasure = field(
        metadata={
            "name": "hpsRaise",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    hps_base_text: CtHpsMeasure = field(
        metadata={
            "name": "hpsBaseText",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    lid: CtLang = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
    dirty: CtOnOff2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
