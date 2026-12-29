from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_color_1 import CtColor1
from ooxml.models.ct_tlanim_variant import CtTlanimVariant
from ooxml.models.ct_tlbehavior_attribute_name_list import (
    CtTlbehaviorAttributeNameList,
)
from ooxml.models.ct_tlby_animate_color_transform import (
    CtTlbyAnimateColorTransform,
)
from ooxml.models.ct_tliterate_data import CtTliterateData
from ooxml.models.ct_tlpoint import CtTlpoint
from ooxml.models.ct_tltime_animate_value_list import CtTltimeAnimateValueList
from ooxml.models.ct_tltime_condition import CtTltimeCondition
from ooxml.models.ct_tltime_condition_list import CtTltimeConditionList
from ooxml.models.ct_tltime_target_element import CtTltimeTargetElement
from ooxml.models.st_tlanimate_behavior_calc_mode import (
    StTlanimateBehaviorCalcMode,
)
from ooxml.models.st_tlanimate_behavior_value_type import (
    StTlanimateBehaviorValueType,
)
from ooxml.models.st_tlanimate_color_direction import StTlanimateColorDirection
from ooxml.models.st_tlanimate_color_space import StTlanimateColorSpace
from ooxml.models.st_tlanimate_effect_transition import (
    StTlanimateEffectTransition,
)
from ooxml.models.st_tlanimate_motion_behavior_origin import (
    StTlanimateMotionBehaviorOrigin,
)
from ooxml.models.st_tlanimate_motion_path_edit_mode import (
    StTlanimateMotionPathEditMode,
)
from ooxml.models.st_tlbehavior_accumulate_type import (
    StTlbehaviorAccumulateType,
)
from ooxml.models.st_tlbehavior_additive_type import StTlbehaviorAdditiveType
from ooxml.models.st_tlbehavior_override_type import StTlbehaviorOverrideType
from ooxml.models.st_tlbehavior_transform_type import StTlbehaviorTransformType
from ooxml.models.st_tlcommand_type import StTlcommandType
from ooxml.models.st_tlnext_action_type import StTlnextActionType
from ooxml.models.st_tlprevious_action_type import StTlpreviousActionType
from ooxml.models.st_tltime_indefinite import StTltimeIndefinite
from ooxml.models.st_tltime_node_fill_type import StTltimeNodeFillType
from ooxml.models.st_tltime_node_master_relation import (
    StTltimeNodeMasterRelation,
)
from ooxml.models.st_tltime_node_preset_class_type import (
    StTltimeNodePresetClassType,
)
from ooxml.models.st_tltime_node_restart_type import StTltimeNodeRestartType
from ooxml.models.st_tltime_node_sync_type import StTltimeNodeSyncType
from ooxml.models.st_tltime_node_type import StTltimeNodeType

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTimeNodeList:
    class Meta:
        name = "CT_TimeNodeList"

    choice: list[
        CtTltimeNodeParallel
        | CtTltimeNodeSequence
        | CtTltimeNodeExclusive
        | CtTlanimateBehavior
        | CtTlanimateColorBehavior
        | CtTlanimateEffectBehavior
        | CtTlanimateMotionBehavior
        | CtTlanimateRotationBehavior
        | CtTlanimateScaleBehavior
        | CtTlcommandBehavior
        | CtTlsetBehavior
        | CtTlmediaNodeAudio
        | CtTlmediaNodeVideo
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "par",
                    "type": ForwardRef("CtTltimeNodeParallel"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "seq",
                    "type": ForwardRef("CtTltimeNodeSequence"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "excl",
                    "type": ForwardRef("CtTltimeNodeExclusive"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "anim",
                    "type": ForwardRef("CtTlanimateBehavior"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "animClr",
                    "type": ForwardRef("CtTlanimateColorBehavior"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "animEffect",
                    "type": ForwardRef("CtTlanimateEffectBehavior"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "animMotion",
                    "type": ForwardRef("CtTlanimateMotionBehavior"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "animRot",
                    "type": ForwardRef("CtTlanimateRotationBehavior"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "animScale",
                    "type": ForwardRef("CtTlanimateScaleBehavior"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "cmd",
                    "type": ForwardRef("CtTlcommandBehavior"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "set",
                    "type": ForwardRef("CtTlsetBehavior"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "audio",
                    "type": ForwardRef("CtTlmediaNodeAudio"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "video",
                    "type": ForwardRef("CtTlmediaNodeVideo"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class CtTlcommonTimeNodeData:
    class Meta:
        name = "CT_TLCommonTimeNodeData"

    st_cond_lst: CtTltimeConditionList | None = field(
        default=None,
        metadata={
            "name": "stCondLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    end_cond_lst: CtTltimeConditionList | None = field(
        default=None,
        metadata={
            "name": "endCondLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    end_sync: CtTltimeCondition | None = field(
        default=None,
        metadata={
            "name": "endSync",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    iterate: CtTliterateData | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    child_tn_lst: CtTimeNodeList | None = field(
        default=None,
        metadata={
            "name": "childTnLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    sub_tn_lst: CtTimeNodeList | None = field(
        default=None,
        metadata={
            "name": "subTnLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    id: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    preset_id: int | None = field(
        default=None,
        metadata={
            "name": "presetID",
            "type": "Attribute",
        },
    )
    preset_class: StTltimeNodePresetClassType | None = field(
        default=None,
        metadata={
            "name": "presetClass",
            "type": "Attribute",
        },
    )
    preset_subtype: int | None = field(
        default=None,
        metadata={
            "name": "presetSubtype",
            "type": "Attribute",
        },
    )
    dur: int | StTltimeIndefinite | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    repeat_count: int | StTltimeIndefinite = field(
        default=1000,
        metadata={
            "name": "repeatCount",
            "type": "Attribute",
        },
    )
    repeat_dur: int | StTltimeIndefinite | None = field(
        default=None,
        metadata={
            "name": "repeatDur",
            "type": "Attribute",
        },
    )
    spd: int | str = field(
        default="100%",
        metadata={
            "type": "Attribute",
        },
    )
    accel: int | str = field(
        default="0%",
        metadata={
            "type": "Attribute",
        },
    )
    decel: int | str = field(
        default="0%",
        metadata={
            "type": "Attribute",
        },
    )
    auto_rev: bool = field(
        default=False,
        metadata={
            "name": "autoRev",
            "type": "Attribute",
        },
    )
    restart: StTltimeNodeRestartType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fill: StTltimeNodeFillType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sync_behavior: StTltimeNodeSyncType | None = field(
        default=None,
        metadata={
            "name": "syncBehavior",
            "type": "Attribute",
        },
    )
    tm_filter: str | None = field(
        default=None,
        metadata={
            "name": "tmFilter",
            "type": "Attribute",
        },
    )
    evt_filter: str | None = field(
        default=None,
        metadata={
            "name": "evtFilter",
            "type": "Attribute",
        },
    )
    display: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    master_rel: StTltimeNodeMasterRelation | None = field(
        default=None,
        metadata={
            "name": "masterRel",
            "type": "Attribute",
        },
    )
    bld_lvl: int | None = field(
        default=None,
        metadata={
            "name": "bldLvl",
            "type": "Attribute",
        },
    )
    grp_id: int | None = field(
        default=None,
        metadata={
            "name": "grpId",
            "type": "Attribute",
        },
    )
    after_effect: bool | None = field(
        default=None,
        metadata={
            "name": "afterEffect",
            "type": "Attribute",
        },
    )
    node_type: StTltimeNodeType | None = field(
        default=None,
        metadata={
            "name": "nodeType",
            "type": "Attribute",
        },
    )
    node_ph: bool | None = field(
        default=None,
        metadata={
            "name": "nodePh",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtTlcommonBehaviorData:
    class Meta:
        name = "CT_TLCommonBehaviorData"

    c_tn: CtTlcommonTimeNodeData = field(
        metadata={
            "name": "cTn",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    tgt_el: CtTltimeTargetElement = field(
        metadata={
            "name": "tgtEl",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    attr_name_lst: CtTlbehaviorAttributeNameList | None = field(
        default=None,
        metadata={
            "name": "attrNameLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    additive: StTlbehaviorAdditiveType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    accumulate: StTlbehaviorAccumulateType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    xfrm_type: StTlbehaviorTransformType | None = field(
        default=None,
        metadata={
            "name": "xfrmType",
            "type": "Attribute",
        },
    )
    from_value: str | None = field(
        default=None,
        metadata={
            "name": "from",
            "type": "Attribute",
        },
    )
    to: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    by: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rctx: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    override: StTlbehaviorOverrideType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtTlcommonMediaNodeData:
    class Meta:
        name = "CT_TLCommonMediaNodeData"

    c_tn: CtTlcommonTimeNodeData = field(
        metadata={
            "name": "cTn",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    tgt_el: CtTltimeTargetElement = field(
        metadata={
            "name": "tgtEl",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    vol: int | str = field(
        default="50%",
        metadata={
            "type": "Attribute",
        },
    )
    mute: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    num_sld: int = field(
        default=1,
        metadata={
            "name": "numSld",
            "type": "Attribute",
        },
    )
    show_when_stopped: bool = field(
        default=True,
        metadata={
            "name": "showWhenStopped",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtTltimeNodeExclusive:
    class Meta:
        name = "CT_TLTimeNodeExclusive"

    c_tn: CtTlcommonTimeNodeData = field(
        metadata={
            "name": "cTn",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )


@dataclass(kw_only=True)
class CtTltimeNodeParallel:
    class Meta:
        name = "CT_TLTimeNodeParallel"

    c_tn: CtTlcommonTimeNodeData = field(
        metadata={
            "name": "cTn",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )


@dataclass(kw_only=True)
class CtTltimeNodeSequence:
    class Meta:
        name = "CT_TLTimeNodeSequence"

    c_tn: CtTlcommonTimeNodeData = field(
        metadata={
            "name": "cTn",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    prev_cond_lst: CtTltimeConditionList | None = field(
        default=None,
        metadata={
            "name": "prevCondLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    next_cond_lst: CtTltimeConditionList | None = field(
        default=None,
        metadata={
            "name": "nextCondLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    concurrent: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    prev_ac: StTlpreviousActionType | None = field(
        default=None,
        metadata={
            "name": "prevAc",
            "type": "Attribute",
        },
    )
    next_ac: StTlnextActionType | None = field(
        default=None,
        metadata={
            "name": "nextAc",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtTlanimateBehavior:
    class Meta:
        name = "CT_TLAnimateBehavior"

    c_bhvr: CtTlcommonBehaviorData = field(
        metadata={
            "name": "cBhvr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    tav_lst: CtTltimeAnimateValueList | None = field(
        default=None,
        metadata={
            "name": "tavLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    by: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    from_value: str | None = field(
        default=None,
        metadata={
            "name": "from",
            "type": "Attribute",
        },
    )
    to: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    calcmode: StTlanimateBehaviorCalcMode | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value_type: StTlanimateBehaviorValueType | None = field(
        default=None,
        metadata={
            "name": "valueType",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtTlanimateColorBehavior:
    class Meta:
        name = "CT_TLAnimateColorBehavior"

    c_bhvr: CtTlcommonBehaviorData = field(
        metadata={
            "name": "cBhvr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    by: CtTlbyAnimateColorTransform | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    from_value: CtColor1 | None = field(
        default=None,
        metadata={
            "name": "from",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    to: CtColor1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    clr_spc: StTlanimateColorSpace | None = field(
        default=None,
        metadata={
            "name": "clrSpc",
            "type": "Attribute",
        },
    )
    dir: StTlanimateColorDirection | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtTlanimateEffectBehavior:
    class Meta:
        name = "CT_TLAnimateEffectBehavior"

    c_bhvr: CtTlcommonBehaviorData = field(
        metadata={
            "name": "cBhvr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    progress: CtTlanimVariant | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    transition: StTlanimateEffectTransition = field(
        default=StTlanimateEffectTransition.IN,
        metadata={
            "type": "Attribute",
        },
    )
    filter: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    pr_lst: str | None = field(
        default=None,
        metadata={
            "name": "prLst",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtTlanimateMotionBehavior:
    class Meta:
        name = "CT_TLAnimateMotionBehavior"

    c_bhvr: CtTlcommonBehaviorData = field(
        metadata={
            "name": "cBhvr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    by: CtTlpoint | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    from_value: CtTlpoint | None = field(
        default=None,
        metadata={
            "name": "from",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    to: CtTlpoint | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    r_ctr: CtTlpoint | None = field(
        default=None,
        metadata={
            "name": "rCtr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    origin: StTlanimateMotionBehaviorOrigin | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    path: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    path_edit_mode: StTlanimateMotionPathEditMode | None = field(
        default=None,
        metadata={
            "name": "pathEditMode",
            "type": "Attribute",
        },
    )
    r_ang: int | None = field(
        default=None,
        metadata={
            "name": "rAng",
            "type": "Attribute",
        },
    )
    pts_types: str | None = field(
        default=None,
        metadata={
            "name": "ptsTypes",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtTlanimateRotationBehavior:
    class Meta:
        name = "CT_TLAnimateRotationBehavior"

    c_bhvr: CtTlcommonBehaviorData = field(
        metadata={
            "name": "cBhvr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    by: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    from_value: int | None = field(
        default=None,
        metadata={
            "name": "from",
            "type": "Attribute",
        },
    )
    to: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtTlanimateScaleBehavior:
    class Meta:
        name = "CT_TLAnimateScaleBehavior"

    c_bhvr: CtTlcommonBehaviorData = field(
        metadata={
            "name": "cBhvr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    by: CtTlpoint | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    from_value: CtTlpoint | None = field(
        default=None,
        metadata={
            "name": "from",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    to: CtTlpoint | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    zoom_contents: bool | None = field(
        default=None,
        metadata={
            "name": "zoomContents",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtTlcommandBehavior:
    class Meta:
        name = "CT_TLCommandBehavior"

    c_bhvr: CtTlcommonBehaviorData = field(
        metadata={
            "name": "cBhvr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    type_value: StTlcommandType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    cmd: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtTlmediaNodeAudio:
    class Meta:
        name = "CT_TLMediaNodeAudio"

    c_media_node: CtTlcommonMediaNodeData = field(
        metadata={
            "name": "cMediaNode",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    is_narration: bool = field(
        default=False,
        metadata={
            "name": "isNarration",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtTlmediaNodeVideo:
    class Meta:
        name = "CT_TLMediaNodeVideo"

    c_media_node: CtTlcommonMediaNodeData = field(
        metadata={
            "name": "cMediaNode",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    full_scrn: bool = field(
        default=False,
        metadata={
            "name": "fullScrn",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class CtTlsetBehavior:
    class Meta:
        name = "CT_TLSetBehavior"

    c_bhvr: CtTlcommonBehaviorData = field(
        metadata={
            "name": "cBhvr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    to: CtTlanimVariant | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
