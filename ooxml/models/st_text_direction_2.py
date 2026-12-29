from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StTextDirection2(StrEnum):
    TB = "tb"
    RL = "rl"
    LR = "lr"
    TB_V = "tbV"
    RL_V = "rlV"
    LR_V = "lrV"
    BT_LR = "btLr"
    LR_TB = "lrTb"
    LR_TB_V = "lrTbV"
    TB_LR_V = "tbLrV"
    TB_RL = "tbRl"
    TB_RL_V = "tbRlV"
