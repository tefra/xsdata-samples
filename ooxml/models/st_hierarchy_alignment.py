from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StHierarchyAlignment(StrEnum):
    T_L = "tL"
    T_R = "tR"
    T_CTR_CH = "tCtrCh"
    T_CTR_DES = "tCtrDes"
    B_L = "bL"
    B_R = "bR"
    B_CTR_CH = "bCtrCh"
    B_CTR_DES = "bCtrDes"
    L_T = "lT"
    L_B = "lB"
    L_CTR_CH = "lCtrCh"
    L_CTR_DES = "lCtrDes"
    R_T = "rT"
    R_B = "rB"
    R_CTR_CH = "rCtrCh"
    R_CTR_DES = "rCtrDes"
