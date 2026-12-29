from ooxml.models.ct_application_non_visual_drawing_props import CtApplicationNonVisualDrawingProps
from ooxml.models.ct_color_mapping_override import CtColorMappingOverride
from ooxml.models.ct_common_slide_data import CtCommonSlideData
from ooxml.models.ct_empty_element import CtEmptyElement
from ooxml.models.ct_graphical_object_data import CtGraphicalObjectData
from ooxml.models.ct_graphical_object_frame_2 import CtGraphicalObjectFrame2
from ooxml.models.ct_graphical_object_frame_locking import CtGraphicalObjectFrameLocking
from ooxml.models.ct_graphical_object_frame_non_visual_2 import CtGraphicalObjectFrameNonVisual2
from ooxml.models.ct_group_shape_3 import CtGroupShape3
from ooxml.models.ct_group_shape_non_visual_3 import CtGroupShapeNonVisual3
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_group_transform2_d import CtGroupTransform2D
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import CtNonVisualDrawingShapeProps
from ooxml.models.ct_non_visual_graphic_frame_properties import CtNonVisualGraphicFrameProperties
from ooxml.models.ct_non_visual_group_drawing_shape_props import CtNonVisualGroupDrawingShapeProps
from ooxml.models.ct_ole_object_embed import CtOleObjectEmbed
from ooxml.models.ct_placeholder_2 import CtPlaceholder2
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_regular_text_run import CtRegularTextRun
from ooxml.models.ct_shape_5 import CtShape5
from ooxml.models.ct_shape_locking import CtShapeLocking
from ooxml.models.ct_shape_non_visual_3 import CtShapeNonVisual3
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_slide_transition import CtSlideTransition
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.graphic import Graphic
from ooxml.models.ole_obj import OleObj
from ooxml.models.sld import Sld
from ooxml.models.st_ole_object_follow_color_scheme import StOleObjectFollowColorScheme
from ooxml.models.st_placeholder_type import StPlaceholderType


obj = Sld(
    c_sld=CtCommonSlideData(
        sp_tree=CtGroupShape3(
            nv_grp_sp_pr=CtGroupShapeNonVisual3(
                c_nv_pr=CtNonVisualDrawingProps(
                    id=1,
                    name=''
                ),
                c_nv_grp_sp_pr=CtNonVisualGroupDrawingShapeProps(

                ),
                nv_pr=CtApplicationNonVisualDrawingProps(

                )
            ),
            grp_sp_pr=CtGroupShapeProperties(
                xfrm=CtGroupTransform2D(
                    off=CtPoint2D(
                        x=0,
                        y=0
                    ),
                    ext=CtPositiveSize2D(
                        cx=0,
                        cy=0
                    ),
                    ch_off=CtPoint2D(
                        x=0,
                        y=0
                    ),
                    ch_ext=CtPositiveSize2D(
                        cx=0,
                        cy=0
                    )
                )
            ),
            choice=[
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=8194,
                            name='Rectangle 2'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True,
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                type_value=StPlaceholderType.TITLE
                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(

                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(

                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US'
                                        ),
                                        t='Two Charts'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtGraphicalObjectFrame2(
                    nv_graphic_frame_pr=CtGraphicalObjectFrameNonVisual2(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=8196,
                            name='Object 4'
                        ),
                        c_nv_graphic_frame_pr=CtNonVisualGraphicFrameProperties(
                            graphic_frame_locks=CtGraphicalObjectFrameLocking(
                                no_change_aspect=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    xfrm=CtTransform2D(
                        off=CtPoint2D(
                            x=5257800,
                            y=1676400
                        ),
                        ext=CtPositiveSize2D(
                            cx=3733800,
                            cy=4398963
                        )
                    ),
                    graphic=Graphic(
                        graphic_data=CtGraphicalObjectData(
                            any_element=[
                                OleObj(
                                    embed_or_link=CtOleObjectEmbed(
                                        follow_color_scheme=StOleObjectFollowColorScheme.FULL
                                    ),
                                    spid='_x0000_s8196',
                                    name='Chart',
                                    id='rId3',
                                    img_w=5782056,
                                    img_h=3886810,
                                    prog_id='MSGraph.Chart.8'
                                ),
                            ],
                            uri='http://schemas.openxmlformats.org/presentationml/2006/ole'
                        )
                    )
                ),
                CtGraphicalObjectFrame2(
                    nv_graphic_frame_pr=CtGraphicalObjectFrameNonVisual2(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=8197,
                            name='Object 5'
                        ),
                        c_nv_graphic_frame_pr=CtNonVisualGraphicFrameProperties(
                            graphic_frame_locks=CtGraphicalObjectFrameLocking(
                                no_change_aspect=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    xfrm=CtTransform2D(
                        off=CtPoint2D(
                            x=1676400,
                            y=1981200
                        ),
                        ext=CtPositiveSize2D(
                            cx=3200400,
                            cy=3657600
                        )
                    ),
                    graphic=Graphic(
                        graphic_data=CtGraphicalObjectData(
                            any_element=[
                                OleObj(
                                    embed_or_link=CtOleObjectEmbed(
                                        follow_color_scheme=StOleObjectFollowColorScheme.FULL
                                    ),
                                    spid='_x0000_s8197',
                                    name='Chart',
                                    id='rId4',
                                    img_w=6010656,
                                    img_h=4039210,
                                    prog_id='MSGraph.Chart.8'
                                ),
                            ],
                            uri='http://schemas.openxmlformats.org/presentationml/2006/ole'
                        )
                    )
                ),
            ]
        )
    ),
    clr_map_ovr=CtColorMappingOverride(
        master_clr_mapping_or_override_clr_mapping=CtEmptyElement(

        )
    ),
    transition=CtSlideTransition(
        adv_tm=3728
    )
)
