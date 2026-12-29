from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cnf import CtCnf
from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_headers_2 import CtHeaders2
from ooxml.models.ct_hmerge import CtHmerge
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_shd import CtShd
from ooxml.models.ct_tbl_width import CtTblWidth
from ooxml.models.ct_tc_borders import CtTcBorders
from ooxml.models.ct_tc_mar import CtTcMar
from ooxml.models.ct_text_direction import CtTextDirection
from ooxml.models.ct_vertical_jc import CtVerticalJc
from ooxml.models.ct_vmerge import CtVmerge

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTcPrBase:
    class Meta:
        name = "CT_TcPrBase"

    cnf_style: CtCnf | None = field(
        default=None,
        metadata={
            "name": "cnfStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tc_w: CtTblWidth | None = field(
        default=None,
        metadata={
            "name": "tcW",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    grid_span: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "gridSpan",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    h_merge: CtHmerge | None = field(
        default=None,
        metadata={
            "name": "hMerge",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    v_merge: CtVmerge | None = field(
        default=None,
        metadata={
            "name": "vMerge",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tc_borders: CtTcBorders | None = field(
        default=None,
        metadata={
            "name": "tcBorders",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    shd: CtShd | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    no_wrap: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "noWrap",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tc_mar: CtTcMar | None = field(
        default=None,
        metadata={
            "name": "tcMar",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    text_direction: CtTextDirection | None = field(
        default=None,
        metadata={
            "name": "textDirection",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tc_fit_text: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "tcFitText",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    v_align: CtVerticalJc | None = field(
        default=None,
        metadata={
            "name": "vAlign",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    hide_mark: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "hideMark",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    headers: CtHeaders2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
