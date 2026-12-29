from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mi
from mathml.models.org.w3.pkg_1998.math.math_ml import Mlabeledtr
from mathml.models.org.w3.pkg_1998.math.math_ml import Mn
from mathml.models.org.w3.pkg_1998.math.math_ml import Mo
from mathml.models.org.w3.pkg_1998.math.math_ml import Mrow
from mathml.models.org.w3.pkg_1998.math.math_ml import Msup
from mathml.models.org.w3.pkg_1998.math.math_ml import Mtable
from mathml.models.org.w3.pkg_1998.math.math_ml import Mtd
from mathml.models.org.w3.pkg_1998.math.math_ml import Mtext


obj = Math(
    choice=[
        Mtable(
            mtr_or_mlabeledtr=[
                Mlabeledtr(
                    mtd=[
                        Mtd(
                            choice=[
                                Mtext(
                                    content=[
                                        ' (2.1) ',
                                    ]
                                ),
                            ]
                        ),
                        Mtd(
                            choice=[
                                Mrow(
                                    choice=[
                                        Mi(
                                            content=[
                                                'E',
                                            ]
                                        ),
                                        Mo(
                                            content=[
                                                '=',
                                            ]
                                        ),
                                        Mrow(
                                            choice=[
                                                Mi(
                                                    content=[
                                                        'm',
                                                    ]
                                                ),
                                                Mo(
                                                    content=[
                                                        '&#x2062;',
                                                    ]
                                                ),
                                                Msup(
                                                    choice=[
                                                        Mi(
                                                            content=[
                                                                'c',
                                                            ]
                                                        ),
                                                        Mn(
                                                            content=[
                                                                '2',
                                                            ]
                                                        ),
                                                    ]
                                                ),
                                            ]
                                        ),
                                    ]
                                ),
                            ]
                        ),
                    ],
                    id='e-is-m-c-square'
                ),
            ]
        ),
    ]
)
