from ooxml.models.chart_space import ChartSpace
from ooxml.models.ct_ax_pos import CtAxPos
from ooxml.models.ct_bar_chart import CtBarChart
from ooxml.models.ct_bar_dir import CtBarDir
from ooxml.models.ct_bar_grouping import CtBarGrouping
from ooxml.models.ct_bar_ser import CtBarSer
from ooxml.models.ct_boolean_2 import CtBoolean2
from ooxml.models.ct_cat_ax import CtCatAx
from ooxml.models.ct_chart import CtChart
from ooxml.models.ct_chart_lines import CtChartLines
from ooxml.models.ct_cross_between import CtCrossBetween
from ooxml.models.ct_crosses import CtCrosses
from ooxml.models.ct_header_footer_1 import CtHeaderFooter1
from ooxml.models.ct_layout import CtLayout
from ooxml.models.ct_lbl_algn import CtLblAlgn
from ooxml.models.ct_lbl_offset import CtLblOffset
from ooxml.models.ct_legend import CtLegend
from ooxml.models.ct_legend_pos import CtLegendPos
from ooxml.models.ct_num_data import CtNumData
from ooxml.models.ct_num_data_source import CtNumDataSource
from ooxml.models.ct_num_fmt_1 import CtNumFmt1
from ooxml.models.ct_num_ref import CtNumRef
from ooxml.models.ct_num_val import CtNumVal
from ooxml.models.ct_orientation import CtOrientation
from ooxml.models.ct_page_margins_1 import CtPageMargins1
from ooxml.models.ct_page_setup_1 import CtPageSetup1
from ooxml.models.ct_plot_area import CtPlotArea
from ooxml.models.ct_print_settings import CtPrintSettings
from ooxml.models.ct_scaling import CtScaling
from ooxml.models.ct_style_1 import CtStyle1
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_language_id import CtTextLanguageId
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_text_paragraph_properties import CtTextParagraphProperties
from ooxml.models.ct_tick_lbl_pos import CtTickLblPos
from ooxml.models.ct_unsigned_int import CtUnsignedInt
from ooxml.models.ct_val_ax import CtValAx
from ooxml.models.st_ax_pos import StAxPos
from ooxml.models.st_cross_between import StCrossBetween
from ooxml.models.st_crosses import StCrosses
from ooxml.models.st_lbl_algn import StLblAlgn


obj = ChartSpace(
    lang=CtTextLanguageId(
        val='zh-CN'
    ),
    style=CtStyle1(
        val=13
    ),
    chart=CtChart(
        plot_area=CtPlotArea(
            layout=CtLayout(

            ),
            choice=[
                CtBarChart(
                    bar_dir=CtBarDir(

                    ),
                    grouping=CtBarGrouping(

                    ),
                    ser=[
                        CtBarSer(
                            idx=CtUnsignedInt(
                                val=0
                            ),
                            order=CtUnsignedInt(
                                val=0
                            ),
                            val=CtNumDataSource(
                                num_ref_or_num_lit=CtNumRef(
                                    f='Sheet1!$G$1:$G$3',
                                    num_cache=CtNumData(
                                        format_code='General',
                                        pt_count=CtUnsignedInt(
                                            val=3
                                        ),
                                        pt=[
                                            CtNumVal(
                                                v='1',
                                                idx=0
                                            ),
                                            CtNumVal(
                                                v='2',
                                                idx=1
                                            ),
                                            CtNumVal(
                                                v='3',
                                                idx=2
                                            ),
                                        ]
                                    )
                                )
                            )
                        ),
                    ],
                    ax_id=[
                        CtUnsignedInt(
                            val=56119680
                        ),
                        CtUnsignedInt(
                            val=56121216
                        ),
                    ]
                ),
            ],
            choice_1=[
                CtCatAx(
                    ax_id=CtUnsignedInt(
                        val=56119680
                    ),
                    scaling=CtScaling(
                        orientation=CtOrientation(

                        )
                    ),
                    ax_pos=CtAxPos(
                        val=StAxPos.B
                    ),
                    tick_lbl_pos=CtTickLblPos(

                    ),
                    tx_pr=CtTextBody(
                        body_pr=CtTextBodyProperties(

                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    def_rpr=CtTextCharacterProperties(
                                        lang='en-US'
                                    )
                                ),
                                end_para_rpr=CtTextCharacterProperties(
                                    lang='zh-CN'
                                )
                            ),
                        ]
                    ),
                    cross_ax=CtUnsignedInt(
                        val=56121216
                    ),
                    crosses_or_crosses_at=CtCrosses(
                        val=StCrosses.AUTO_ZERO
                    ),
                    auto=CtBoolean2(

                    ),
                    lbl_algn=CtLblAlgn(
                        val=StLblAlgn.CTR
                    ),
                    lbl_offset=CtLblOffset(
                        val=100
                    )
                ),
                CtValAx(
                    ax_id=CtUnsignedInt(
                        val=56121216
                    ),
                    scaling=CtScaling(
                        orientation=CtOrientation(

                        )
                    ),
                    ax_pos=CtAxPos(
                        val=StAxPos.L
                    ),
                    major_gridlines=CtChartLines(

                    ),
                    num_fmt=CtNumFmt1(
                        format_code='General',
                        source_linked=True
                    ),
                    tick_lbl_pos=CtTickLblPos(

                    ),
                    tx_pr=CtTextBody(
                        body_pr=CtTextBodyProperties(

                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                p_pr=CtTextParagraphProperties(
                                    def_rpr=CtTextCharacterProperties(
                                        lang='en-US'
                                    )
                                ),
                                end_para_rpr=CtTextCharacterProperties(
                                    lang='zh-CN'
                                )
                            ),
                        ]
                    ),
                    cross_ax=CtUnsignedInt(
                        val=56119680
                    ),
                    crosses_or_crosses_at=CtCrosses(
                        val=StCrosses.AUTO_ZERO
                    ),
                    cross_between=CtCrossBetween(
                        val=StCrossBetween.BETWEEN
                    )
                ),
            ]
        ),
        legend=CtLegend(
            legend_pos=CtLegendPos(

            ),
            layout=CtLayout(

            ),
            tx_pr=CtTextBody(
                body_pr=CtTextBodyProperties(

                ),
                lst_style=CtTextListStyle(

                ),
                p=[
                    CtTextParagraph(
                        p_pr=CtTextParagraphProperties(
                            def_rpr=CtTextCharacterProperties(
                                lang='en-US'
                            )
                        ),
                        end_para_rpr=CtTextCharacterProperties(
                            lang='zh-CN'
                        )
                    ),
                ]
            )
        ),
        plot_vis_only=CtBoolean2(

        )
    ),
    print_settings=CtPrintSettings(
        header_footer=CtHeaderFooter1(

        ),
        page_margins=CtPageMargins1(
            l=0.7000000000000006,
            r=0.7000000000000006,
            t=0.7500000000000008,
            b=0.7500000000000008,
            header=0.3000000000000003,
            footer=0.3000000000000003
        ),
        page_setup=CtPageSetup1(
            horizontal_dpi=1,
            vertical_dpi=1
        )
    )
)
