from ooxml.models.ct_adj_lst import CtAdjLst
from ooxml.models.ct_algorithm import CtAlgorithm
from ooxml.models.ct_background_formatting import CtBackgroundFormatting
from ooxml.models.ct_bullet_enabled import CtBulletEnabled
from ooxml.models.ct_categories import CtCategories
from ooxml.models.ct_category import CtCategory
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
from ooxml.models.st_axis_type import StAxisType
from ooxml.models.st_bool_operator import StBoolOperator
from ooxml.models.st_constraint_relationship import StConstraintRelationship
from ooxml.models.st_constraint_type import StConstraintType
from ooxml.models.st_continue_direction import StContinueDirection
from ooxml.models.st_diagram_horizontal_alignment import StDiagramHorizontalAlignment
from ooxml.models.st_direction_1 import StDirection1
from ooxml.models.st_element_type import StElementType
from ooxml.models.st_flow_direction import StFlowDirection
from ooxml.models.st_function_argument import StFunctionArgument
from ooxml.models.st_function_operator import StFunctionOperator
from ooxml.models.st_function_type import StFunctionType
from ooxml.models.st_grow_direction import StGrowDirection
from ooxml.models.st_layout_shape_type import StLayoutShapeType
from ooxml.models.st_parameter_id import StParameterId
from ooxml.models.st_pt_type import StPtType
from ooxml.models.st_resize_handles_str import StResizeHandlesStr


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
                pri=400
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
                    CtPt(
                        pr_set=CtElemPropSet(
                            phldr=True
                        ),
                        model_id=4
                    ),
                    CtPt(
                        pr_set=CtElemPropSet(
                            phldr=True
                        ),
                        model_id=5
                    ),
                ]
            ),
            cxn_lst=CtCxnList(
                cxn=[
                    CtCxn(
                        model_id=6,
                        src_id=0,
                        dest_id=1,
                        src_ord=0,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=7,
                        src_id=0,
                        dest_id=2,
                        src_ord=1,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=8,
                        src_id=0,
                        dest_id=3,
                        src_ord=2,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=9,
                        src_id=0,
                        dest_id=4,
                        src_ord=3,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=10,
                        src_id=0,
                        dest_id=5,
                        src_ord=4,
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
                        model_id=3,
                        src_id=0,
                        dest_id=1,
                        src_ord=0,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=4,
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
                    CtPt(
                        model_id=5
                    ),
                    CtPt(
                        model_id=6
                    ),
                ]
            ),
            cxn_lst=CtCxnList(
                cxn=[
                    CtCxn(
                        model_id=7,
                        src_id=0,
                        dest_id=1,
                        src_ord=0,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=8,
                        src_id=0,
                        dest_id=2,
                        src_ord=1,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=9,
                        src_id=0,
                        dest_id=3,
                        src_ord=2,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=10,
                        src_id=0,
                        dest_id=4,
                        src_ord=3,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=11,
                        src_id=0,
                        dest_id=5,
                        src_ord=4,
                        dest_ord=0
                    ),
                    CtCxn(
                        model_id=12,
                        src_id=0,
                        dest_id=6,
                        src_ord=5,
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
                                        type_value=StParameterId.GR_DIR,
                                        val=StGrowDirection.T_L
                                    ),
                                    CtParameter1(
                                        type_value=StParameterId.FLOW_DIR,
                                        val=StFlowDirection.ROW
                                    ),
                                    CtParameter1(
                                        type_value=StParameterId.CONT_DIR,
                                        val=StContinueDirection.SAME_DIR
                                    ),
                                    CtParameter1(
                                        type_value=StParameterId.OFF,
                                        val=StDiagramHorizontalAlignment.CTR
                                    ),
                                ],
                                type_value=StAlgorithmType.SNAKE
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
                                    type_value=StParameterId.GR_DIR,
                                    val=StGrowDirection.T_R
                                ),
                                CtParameter1(
                                    type_value=StParameterId.FLOW_DIR,
                                    val=StFlowDirection.ROW
                                ),
                                CtParameter1(
                                    type_value=StParameterId.CONT_DIR,
                                    val=StContinueDirection.SAME_DIR
                                ),
                                CtParameter1(
                                    type_value=StParameterId.OFF,
                                    val=StDiagramHorizontalAlignment.CTR
                                ),
                            ],
                            type_value=StAlgorithmType.SNAKE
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
                        for_name='node',
                        ref_type=StConstraintType.W
                    ),
                    CtConstraint(
                        type_value=StConstraintType.H,
                        for_value=StConstraintRelationship.CH,
                        for_name='node',
                        ref_type=StConstraintType.W,
                        ref_for=StConstraintRelationship.CH,
                        ref_for_name='node',
                        fact=0.6
                    ),
                    CtConstraint(
                        type_value=StConstraintType.W,
                        for_value=StConstraintRelationship.CH,
                        for_name='sibTrans',
                        ref_type=StConstraintType.W,
                        ref_for=StConstraintRelationship.CH,
                        ref_for_name='node',
                        fact=0.1
                    ),
                    CtConstraint(
                        type_value=StConstraintType.SP,
                        ref_type=StConstraintType.W,
                        ref_for=StConstraintRelationship.CH,
                        ref_for_name='sibTrans'
                    ),
                    CtConstraint(
                        type_value=StConstraintType.PRIM_FONT_SZ,
                        for_value=StConstraintRelationship.CH,
                        for_name='node',
                        op=StBoolOperator.EQU,
                        val=65.0
                    ),
                ]
            ),
            CtRules1(

            ),
            CtForEach(
                choice=[
                    CtLayoutNode(
                        choice=[
                            CtLayoutVariablePropertySet(
                                bullet_enabled=CtBulletEnabled(
                                    val=True
                                )
                            ),
                            CtAlgorithm(
                                type_value=StAlgorithmType.TX
                            ),
                            CtShape1(
                                adj_lst=CtAdjLst(

                                ),
                                type_value=StLayoutShapeType.RECT
                            ),
                            CtPresentationOf(
                                axis=[
                                    StAxisType.DES_OR_SELF,
                                ],
                                pt_type=[
                                    StElementType.NODE,
                                ]
                            ),
                            CtConstraints(
                                constr=[
                                    CtConstraint(
                                        type_value=StConstraintType.L_MARG,
                                        ref_type=StConstraintType.PRIM_FONT_SZ,
                                        fact=0.3
                                    ),
                                    CtConstraint(
                                        type_value=StConstraintType.R_MARG,
                                        ref_type=StConstraintType.PRIM_FONT_SZ,
                                        fact=0.3
                                    ),
                                    CtConstraint(
                                        type_value=StConstraintType.T_MARG,
                                        ref_type=StConstraintType.PRIM_FONT_SZ,
                                        fact=0.3
                                    ),
                                    CtConstraint(
                                        type_value=StConstraintType.B_MARG,
                                        ref_type=StConstraintType.PRIM_FONT_SZ,
                                        fact=0.3
                                    ),
                                ]
                            ),
                            CtRules1(
                                rule=[
                                    CtNumericRule(
                                        type_value=StConstraintType.PRIM_FONT_SZ,
                                        val=5.0,
                                        fact=float("nan"),
                                        max=float("nan")
                                    ),
                                ]
                            ),
                        ],
                        name='node'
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
                                name='sibTrans'
                            ),
                        ],
                        name='Name4',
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
        name='diagram'
    ),
    unique_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
)
