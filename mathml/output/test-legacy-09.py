from mathml.models.org.w3.pkg_1998.math.math_ml import GroupAlignment
from mathml.models.org.w3.pkg_1998.math.math_ml import Maligngroup
from mathml.models.org.w3.pkg_1998.math.math_ml import Malignmark
from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mfrac
from mathml.models.org.w3.pkg_1998.math.math_ml import Mglyph
from mathml.models.org.w3.pkg_1998.math.math_ml import Mi
from mathml.models.org.w3.pkg_1998.math.math_ml import Mn
from mathml.models.org.w3.pkg_1998.math.math_ml import Mrow
from mathml.models.org.w3.pkg_1998.math.math_ml import Msup
from mathml.models.org.w3.pkg_1998.math.math_ml import Mtable
from mathml.models.org.w3.pkg_1998.math.math_ml import Mtd
from mathml.models.org.w3.pkg_1998.math.math_ml import Mtr


obj = Math(
    choice=[
        Mfrac(
            choice=[
                Mn(
                    content=[
                        '1',
                    ]
                ),
                Malignmark(

                ),
            ]
        ),
        Msup(
            choice=[
                Mn(
                    content=[
                        '1',
                    ]
                ),
                Malignmark(

                ),
            ]
        ),
        Mn(
            content=[
                Malignmark(

                ),
            ]
        ),
        Mtable(
            mtr_or_mlabeledtr=[
                Mtr(
                    mtd=[
                        Mtd(
                            choice=[
                                Mn(
                                    content=[
                                        '1',
                                    ]
                                ),
                                Maligngroup(

                                ),
                                Malignmark(

                                ),
                            ],
                            groupalign=[
                                GroupAlignment.LEFT,
                            ]
                        ),
                        Mtd(
                            choice=[
                                Mn(
                                    content=[
                                        '1',
                                    ]
                                ),
                            ],
                            groupalign=[
                                GroupAlignment.LEFT,
                            ]
                        ),
                    ],
                    groupalign='{left}'
                ),
            ],
            groupalign='{left}'
        ),
        Mtable(
            groupalign='{left right} {left right} '
        ),
        Mrow(
            choice=[
                Mi(
                    content=[
                        Mglyph(

                        ),
                    ]
                ),
                Malignmark(

                ),
            ]
        ),
    ]
)
