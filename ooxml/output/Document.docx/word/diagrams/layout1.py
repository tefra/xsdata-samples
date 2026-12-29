from ooxml.models.ct_adj_lst import CtAdjLst
from ooxml.models.ct_algorithm import CtAlgorithm
from ooxml.models.ct_anim_lvl import CtAnimLvl
from ooxml.models.ct_background_formatting import CtBackgroundFormatting
from ooxml.models.ct_bullet_enabled import CtBulletEnabled
from ooxml.models.ct_categories import CtCategories
from ooxml.models.ct_category import CtCategory
from ooxml.models.ct_child_max import CtChildMax
from ooxml.models.ct_constraint import CtConstraint
from ooxml.models.ct_constraints import CtConstraints
from ooxml.models.ct_cxn import CtCxn
from ooxml.models.ct_cxn_list import CtCxnList
from ooxml.models.ct_data_model import CtDataModel
from ooxml.models.ct_description import CtDescription
from ooxml.models.ct_direction import CtDirection
from ooxml.models.ct_elem_prop_set import CtElemPropSet
from ooxml.models.ct_layout_node import CtChoose
from ooxml.models.ct_layout_node import CtForEach
from ooxml.models.ct_layout_node import CtLayoutNode
from ooxml.models.ct_layout_node import CtOtherwise
from ooxml.models.ct_layout_node import CtWhen
from ooxml.models.ct_layout_variable_property_set import CtLayoutVariablePropertySet
from ooxml.models.ct_name import CtName
from ooxml.models.ct_numeric_rule import CtNumericRule
from ooxml.models.ct_parameter_1 import CtParameter1
from ooxml.models.ct_presentation_of import CtPresentationOf
from ooxml.models.ct_pt import CtPt
from ooxml.models.ct_pt_list import CtPtList
from ooxml.models.ct_resize_handles import CtResizeHandles
from ooxml.models.ct_rules_1 import CtRules1
from ooxml.models.ct_sample_data import CtSampleData
from ooxml.models.ct_shape_1 import CtShape1
from ooxml.models.ct_whole_e2o_formatting import CtWholeE2OFormatting
from ooxml.models.layout_def import LayoutDef
from ooxml.models.st_algorithm_type import StAlgorithmType
from ooxml.models.st_anim_lvl_str import StAnimLvlStr
from ooxml.models.st_axis_type import StAxisType
from ooxml.models.st_bool_operator import StBoolOperator
from ooxml.models.st_constraint_relationship import StConstraintRelationship
from ooxml.models.st_constraint_type import StConstraintType
from ooxml.models.st_diagram_horizontal_alignment import StDiagramHorizontalAlignment
from ooxml.models.st_direction_1 import StDirection1
from ooxml.models.st_element_type import StElementType
from ooxml.models.st_function_argument import StFunctionArgument
from ooxml.models.st_function_operator import StFunctionOperator
from ooxml.models.st_function_type import StFunctionType
from ooxml.models.st_layout_shape_type import StLayoutShapeType
from ooxml.models.st_linear_direction import StLinearDirection
from ooxml.models.st_parameter_id import StParameterId
from ooxml.models.st_pt_type import StPtType
from ooxml.models.st_resize_handles_str import StResizeHandlesStr
from ooxml.models.st_vertical_alignment_1 import StVerticalAlignment1


obj = LayoutDef(
    title=[
        CtName(
            val=''
        ),
    ],
    desc=[
        CtDescription(
            val=''
        ),
    ],
    cat_lst=CtCategories(
        cat=[
            CtCategory(
                type_value='list',
                pri=4000
            ),
        ]
    ),
    samp_data=CtSampleData(
        data_model=CtDataModel(
            pt_lst=CtPtList(
                pt=[
                    CtPt(
                        model_id=0,
                        type_value=StPtType.DOC
                    ),
                    CtPt(
                        pr_set=CtElemPropSet(
                            phldr=True
                        ),
                        model_id=1
                    ),
                    CtPt(
                        pr_set=CtElemPropSet(
                            phldr=True
                        ),
                        model_id=2
                    ),
                    CtPt(
                        pr_set=CtElemPropSet(
                            phldr=True
                        ),
                        model_id=3
                    ),
                ]
            ),
            cxn_lst=CtCxnList(
                cxn=[
                    CtCxn(
                        model_id=4,
                        src_id=0,
                        dest_id=1,
                        src_ord=0,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=5,
                        src_id=0,
                        dest_id=2,
                        src_ord=1,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=6,
                        src_id=0,
                        dest_id=3,
                        src_ord=2,
                        dest_ord=0
                    ),
                ]
            ),
            bg=CtBackgroundFormatting(

            ),
            whole=CtWholeE2OFormatting(

            )
        )
    ),
    style_data=CtSampleData(
        data_model=CtDataModel(
            pt_lst=CtPtList(
                pt=[
                    CtPt(
                        model_id=0,
                        type_value=StPtType.DOC
                    ),
                    CtPt(
                        model_id=1
                    ),
                    CtPt(
                        model_id=2
                    ),
                ]
            ),
            cxn_lst=CtCxnList(
                cxn=[
                    CtCxn(
                        model_id=4,
                        src_id=0,
                        dest_id=1,
                        src_ord=0,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=5,
                        src_id=0,
                        dest_id=2,
                        src_ord=1,
                        dest_ord=0
                    ),
                ]
            ),
            bg=CtBackgroundFormatting(

            ),
            whole=CtWholeE2OFormatting(

            )
        )
    ),
    clr_data=CtSampleData(
        data_model=CtDataModel(
            pt_lst=CtPtList(
                pt=[
                    CtPt(
                        model_id=0,
                        type_value=StPtType.DOC
                    ),
                    CtPt(
                        model_id=1
                    ),
                    CtPt(
                        model_id=2
                    ),
                    CtPt(
                        model_id=3
                    ),
                    CtPt(
                        model_id=4
                    ),
                ]
            ),
            cxn_lst=CtCxnList(
                cxn=[
                    CtCxn(
                        model_id=5,
                        src_id=0,
                        dest_id=1,
                        src_ord=0,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=6,
                        src_id=0,
                        dest_id=2,
                        src_ord=1,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=7,
                        src_id=0,
                        dest_id=3,
                        src_ord=2,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=8,
                        src_id=0,
                        dest_id=4,
                        src_ord=3,
                        dest_ord=0
                    ),
                ]
            ),
            bg=CtBackgroundFormatting(

            ),
            whole=CtWholeE2OFormatting(

            )
        )
    ),
    layout_node=CtLayoutNode(
        choice=[
            CtLayoutVariablePropertySet(
                dir=CtDirection(

                ),
                anim_lvl=CtAnimLvl(
                    val=StAnimLvlStr.LVL
                ),
                resize_handles=CtResizeHandles(
                    val=StResizeHandlesStr.EXACT
                )
            ),
            CtChoose(
                if_value=[
                    CtWhen(
                        choice=[
                            CtAlgorithm(
                                param=[
                                    CtParameter1(
                                        type_value=StParameterId.LIN_DIR,
                                        val=StLinearDirection.FROM_T
                                    ),
                                    CtParameter1(
                                        type_value=StParameterId.VERT_ALIGN,
                                        val=StVerticalAlignment1.MID
                                    ),
                                    CtParameter1(
                                        type_value=StParameterId.HORZ_ALIGN,
                                        val=StDiagramHorizontalAlignment.L
                                    ),
                                    CtParameter1(
                                        type_value=StParameterId.NODE_HORZ_ALIGN,
                                        val=StDiagramHorizontalAlignment.L
                                    ),
                                ],
                                type_value=StAlgorithmType.LIN
                            ),
                        ],
                        name='Name1',
                        func=StFunctionType.VAR,
                        arg=StFunctionArgument.DIR,
                        op=StFunctionOperator.EQU,
                        val=StDirection1.NORM
                    ),
                ],
                else_value=CtOtherwise(
                    choice=[
                        CtAlgorithm(
                            param=[
                                CtParameter1(
                                    type_value=StParameterId.LIN_DIR,
                                    val=StLinearDirection.FROM_T
                                ),
                                CtParameter1(
                                    type_value=StParameterId.VERT_ALIGN,
                                    val=StVerticalAlignment1.MID
                                ),
                                CtParameter1(
                                    type_value=StParameterId.HORZ_ALIGN,
                                    val=StDiagramHorizontalAlignment.R
                                ),
                                CtParameter1(
                                    type_value=StParameterId.NODE_HORZ_ALIGN,
                                    val=StDiagramHorizontalAlignment.R
                                ),
                            ],
                            type_value=StAlgorithmType.LIN
                        ),
                    ],
                    name='Name2'
                ),
                name='Name0'
            ),
            CtShape1(
                adj_lst=CtAdjLst(

                )
            ),
            CtPresentationOf(

            ),
            CtConstraints(
                constr=[
                    CtConstraint(
                        type_value=StConstraintType.W,
                        for_value=StConstraintRelationship.CH,
                        for_name='parentLin',
                        ref_type=StConstraintType.W
                    ),
                    CtConstraint(
                        type_value=StConstraintType.H,
                        for_value=StConstraintRelationship.CH,
                        for_name='parentLin',
                        val=float("inf")
                    ),
                    CtConstraint(
                        type_value=StConstraintType.W,
                        for_value=StConstraintRelationship.DES,
                        for_name='parentLeftMargin',
                        ref_type=StConstraintType.W,
                        fact=0.05
                    ),
                    CtConstraint(
                        type_value=StConstraintType.W,
                        for_value=StConstraintRelationship.DES,
                        for_name='parentText',
                        ref_type=StConstraintType.W,
                        fact=0.7
                    ),
                    CtConstraint(
                        type_value=StConstraintType.H,
                        for_value=StConstraintRelationship.DES,
                        for_name='parentText',
                        ref_type=StConstraintType.PRIM_FONT_SZ,
                        ref_for=StConstraintRelationship.DES,
                        ref_for_name='parentText',
                        fact=0.82
                    ),
                    CtConstraint(
                        type_value=StConstraintType.H,
                        for_value=StConstraintRelationship.CH,
                        for_name='negativeSpace',
                        ref_type=StConstraintType.PRIM_FONT_SZ,
                        ref_for=StConstraintRelationship.DES,
                        ref_for_name='parentText',
                        fact=-0.41
                    ),
                    CtConstraint(
                        type_value=StConstraintType.H,
                        for_value=StConstraintRelationship.CH,
                        for_name='negativeSpace',
                        ref_type=StConstraintType.H,
                        ref_for=StConstraintRelationship.DES,
                        ref_for_name='parentText',
                        op=StBoolOperator.LTE,
                        fact=-0.82
                    ),
                    CtConstraint(
                        type_value=StConstraintType.H,
                        for_value=StConstraintRelationship.CH,
                        for_name='negativeSpace',
                        ref_type=StConstraintType.H,
                        ref_for=StConstraintRelationship.DES,
                        ref_for_name='parentText',
                        op=StBoolOperator.GTE,
                        fact=-0.82
                    ),
                    CtConstraint(
                        type_value=StConstraintType.W,
                        for_value=StConstraintRelationship.CH,
                        for_name='childText',
                        ref_type=StConstraintType.W
                    ),
                    CtConstraint(
                        type_value=StConstraintType.H,
                        for_value=StConstraintRelationship.CH,
                        for_name='childText',
                        ref_type=StConstraintType.PRIM_FONT_SZ,
                        ref_for=StConstraintRelationship.DES,
                        ref_for_name='parentText',
                        fact=0.7
                    ),
                    CtConstraint(
                        type_value=StConstraintType.PRIM_FONT_SZ,
                        for_value=StConstraintRelationship.DES,
                        for_name='parentText',
                        val=65.0
                    ),
                    CtConstraint(
                        type_value=StConstraintType.PRIM_FONT_SZ,
                        for_value=StConstraintRelationship.CH,
                        for_name='childText',
                        ref_type=StConstraintType.PRIM_FONT_SZ,
                        ref_for=StConstraintRelationship.DES,
                        ref_for_name='parentText'
                    ),
                    CtConstraint(
                        type_value=StConstraintType.T_MARG,
                        for_value=StConstraintRelationship.CH,
                        for_name='childText',
                        ref_type=StConstraintType.PRIM_FONT_SZ,
                        ref_for=StConstraintRelationship.DES,
                        ref_for_name='parentText',
                        fact=1.64
                    ),
                    CtConstraint(
                        type_value=StConstraintType.T_MARG,
                        for_value=StConstraintRelationship.CH,
                        for_name='childText',
                        ref_type=StConstraintType.H,
                        ref_for=StConstraintRelationship.DES,
                        ref_for_name='parentText',
                        op=StBoolOperator.LTE,
                        fact=3.28
                    ),
                    CtConstraint(
                        type_value=StConstraintType.T_MARG,
                        for_value=StConstraintRelationship.CH,
                        for_name='childText',
                        ref_type=StConstraintType.H,
                        ref_for=StConstraintRelationship.DES,
                        ref_for_name='parentText',
                        op=StBoolOperator.GTE,
                        fact=3.28
                    ),
                    CtConstraint(
                        type_value=StConstraintType.L_MARG,
                        for_value=StConstraintRelationship.CH,
                        for_name='childText',
                        ref_type=StConstraintType.W,
                        fact=0.22
                    ),
                    CtConstraint(
                        type_value=StConstraintType.R_MARG,
                        for_value=StConstraintRelationship.CH,
                        for_name='childText',
                        ref_type=StConstraintType.L_MARG,
                        ref_for=StConstraintRelationship.CH,
                        ref_for_name='childText'
                    ),
                    CtConstraint(
                        type_value=StConstraintType.L_MARG,
                        for_value=StConstraintRelationship.DES,
                        for_name='parentText',
                        ref_type=StConstraintType.W,
                        fact=0.075
                    ),
                    CtConstraint(
                        type_value=StConstraintType.R_MARG,
                        for_value=StConstraintRelationship.DES,
                        for_name='parentText',
                        ref_type=StConstraintType.L_MARG,
                        ref_for=StConstraintRelationship.DES,
                        ref_for_name='parentText'
                    ),
                    CtConstraint(
                        type_value=StConstraintType.H,
                        for_value=StConstraintRelationship.CH,
                        for_name='spaceBetweenRectangles',
                        ref_type=StConstraintType.PRIM_FONT_SZ,
                        ref_for=StConstraintRelationship.DES,
                        ref_for_name='parentText',
                        fact=0.15
                    ),
                ]
            ),
            CtRules1(
                rule=[
                    CtNumericRule(
                        type_value=StConstraintType.PRIM_FONT_SZ,
                        for_value=StConstraintRelationship.DES,
                        for_name='parentText',
                        val=5.0,
                        fact=float("nan"),
                        max=float("nan")
                    ),
                ]
            ),
            CtForEach(
                choice=[
                    CtLayoutNode(
                        choice=[
                            CtChoose(
                                if_value=[
                                    CtWhen(
                                        choice=[
                                            CtAlgorithm(
                                                param=[
                                                    CtParameter1(
                                                        type_value=StParameterId.LIN_DIR,
                                                        val=StLinearDirection.FROM_L
                                                    ),
                                                    CtParameter1(
                                                        type_value=StParameterId.HORZ_ALIGN,
                                                        val=StDiagramHorizontalAlignment.L
                                                    ),
                                                    CtParameter1(
                                                        type_value=StParameterId.NODE_HORZ_ALIGN,
                                                        val=StDiagramHorizontalAlignment.L
                                                    ),
                                                ],
                                                type_value=StAlgorithmType.LIN
                                            ),
                                        ],
                                        name='Name5',
                                        func=StFunctionType.VAR,
                                        arg=StFunctionArgument.DIR,
                                        op=StFunctionOperator.EQU,
                                        val=StDirection1.NORM
                                    ),
                                ],
                                else_value=CtOtherwise(
                                    choice=[
                                        CtAlgorithm(
                                            param=[
                                                CtParameter1(
                                                    type_value=StParameterId.LIN_DIR,
                                                    val=StLinearDirection.FROM_R
                                                ),
                                                CtParameter1(
                                                    type_value=StParameterId.HORZ_ALIGN,
                                                    val=StDiagramHorizontalAlignment.R
                                                ),
                                                CtParameter1(
                                                    type_value=StParameterId.NODE_HORZ_ALIGN,
                                                    val=StDiagramHorizontalAlignment.R
                                                ),
                                            ],
                                            type_value=StAlgorithmType.LIN
                                        ),
                                    ],
                                    name='Name6'
                                ),
                                name='Name4'
                            ),
                            CtShape1(
                                adj_lst=CtAdjLst(

                                )
                            ),
                            CtPresentationOf(

                            ),
                            CtConstraints(

                            ),
                            CtRules1(

                            ),
                            CtLayoutNode(
                                choice=[
                                    CtAlgorithm(
                                        type_value=StAlgorithmType.SP
                                    ),
                                    CtShape1(
                                        adj_lst=CtAdjLst(

                                        ),
                                        type_value=StLayoutShapeType.RECT,
                                        hide_geom=True
                                    ),
                                    CtPresentationOf(
                                        axis=[
                                            StAxisType.SELF,
                                        ]
                                    ),
                                    CtConstraints(
                                        constr=[
                                            CtConstraint(
                                                type_value=StConstraintType.H
                                            ),
                                        ]
                                    ),
                                    CtRules1(

                                    ),
                                ],
                                name='parentLeftMargin'
                            ),
                            CtLayoutNode(
                                choice=[
                                    CtLayoutVariablePropertySet(
                                        ch_max=CtChildMax(
                                            val=0
                                        ),
                                        bullet_enabled=CtBulletEnabled(
                                            val=True
                                        )
                                    ),
                                    CtChoose(
                                        if_value=[
                                            CtWhen(
                                                choice=[
                                                    CtAlgorithm(
                                                        param=[
                                                            CtParameter1(
                                                                type_value=StParameterId.PAR_TX_LTRALIGN,
                                                                val=StDiagramHorizontalAlignment.L
                                                            ),
                                                            CtParameter1(
                                                                type_value=StParameterId.PAR_TX_RTLALIGN,
                                                                val=StDiagramHorizontalAlignment.L
                                                            ),
                                                        ],
                                                        type_value=StAlgorithmType.TX
                                                    ),
                                                ],
                                                name='Name8',
                                                func=StFunctionType.VAR,
                                                arg=StFunctionArgument.DIR,
                                                op=StFunctionOperator.EQU,
                                                val=StDirection1.NORM
                                            ),
                                        ],
                                        else_value=CtOtherwise(
                                            choice=[
                                                CtAlgorithm(
                                                    param=[
                                                        CtParameter1(
                                                            type_value=StParameterId.PAR_TX_LTRALIGN,
                                                            val=StDiagramHorizontalAlignment.R
                                                        ),
                                                        CtParameter1(
                                                            type_value=StParameterId.PAR_TX_RTLALIGN,
                                                            val=StDiagramHorizontalAlignment.R
                                                        ),
                                                    ],
                                                    type_value=StAlgorithmType.TX
                                                ),
                                            ],
                                            name='Name9'
                                        ),
                                        name='Name7'
                                    ),
                                    CtShape1(
                                        adj_lst=CtAdjLst(

                                        ),
                                        type_value=StLayoutShapeType.ROUND_RECT
                                    ),
                                    CtPresentationOf(
                                        axis=[
                                            StAxisType.SELF,
                                        ],
                                        pt_type=[
                                            StElementType.NODE,
                                        ]
                                    ),
                                    CtConstraints(
                                        constr=[
                                            CtConstraint(
                                                type_value=StConstraintType.T_MARG
                                            ),
                                            CtConstraint(
                                                type_value=StConstraintType.B_MARG
                                            ),
                                        ]
                                    ),
                                    CtRules1(

                                    ),
                                ],
                                name='parentText',
                                style_lbl='node1'
                            ),
                        ],
                        name='parentLin'
                    ),
                    CtLayoutNode(
                        choice=[
                            CtAlgorithm(
                                type_value=StAlgorithmType.SP
                            ),
                            CtShape1(
                                adj_lst=CtAdjLst(

                                )
                            ),
                            CtPresentationOf(

                            ),
                            CtConstraints(

                            ),
                            CtRules1(

                            ),
                        ],
                        name='negativeSpace'
                    ),
                    CtLayoutNode(
                        choice=[
                            CtLayoutVariablePropertySet(
                                bullet_enabled=CtBulletEnabled(
                                    val=True
                                )
                            ),
                            CtAlgorithm(
                                param=[
                                    CtParameter1(
                                        type_value=StParameterId.ST_BULLET_LVL,
                                        val=1
                                    ),
                                ],
                                type_value=StAlgorithmType.TX
                            ),
                            CtShape1(
                                adj_lst=CtAdjLst(

                                ),
                                type_value=StLayoutShapeType.RECT,
                                z_order_off=-2
                            ),
                            CtPresentationOf(
                                axis=[
                                    StAxisType.DES,
                                ],
                                pt_type=[
                                    StElementType.NODE,
                                ]
                            ),
                            CtConstraints(
                                constr=[
                                    CtConstraint(
                                        type_value=StConstraintType.SEC_FONT_SZ,
                                        ref_type=StConstraintType.PRIM_FONT_SZ
                                    ),
                                ]
                            ),
                            CtRules1(
                                rule=[
                                    CtNumericRule(
                                        type_value=StConstraintType.H,
                                        val=float("inf"),
                                        fact=float("nan"),
                                        max=float("nan")
                                    ),
                                ]
                            ),
                        ],
                        name='childText',
                        style_lbl='conFgAcc1'
                    ),
                    CtForEach(
                        choice=[
                            CtLayoutNode(
                                choice=[
                                    CtAlgorithm(
                                        type_value=StAlgorithmType.SP
                                    ),
                                    CtShape1(
                                        adj_lst=CtAdjLst(

                                        )
                                    ),
                                    CtPresentationOf(

                                    ),
                                    CtConstraints(

                                    ),
                                    CtRules1(

                                    ),
                                ],
                                name='spaceBetweenRectangles'
                            ),
                        ],
                        name='Name10',
                        axis=[
                            StAxisType.FOLLOW_SIB,
                        ],
                        pt_type=[
                            StElementType.SIB_TRANS,
                        ],
                        cnt=[
                            1,
                        ]
                    ),
                ],
                name='Name3',
                axis=[
                    StAxisType.CH,
                ],
                pt_type=[
                    StElementType.NODE,
                ]
            ),
        ],
        name='linear'
    ),
    unique_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
)
