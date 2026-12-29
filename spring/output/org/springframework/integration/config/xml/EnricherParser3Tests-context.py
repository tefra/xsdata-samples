from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import ConstructorArg
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Enricher
from spring.models.org.springframework.schema.integration import PropertySubElementType
from spring.models.org.springframework.schema.integration import QueueType


obj = Beans(
    choice=[
        Channel(
            id='beanResolveIn'
        ),
        Channel(
            id='beanResolveOut',
            choice=QueueType(

            )
        ),
        Enricher(
            property=[
                PropertySubElementType(
                    name='nested.value',
                    expression='@someBean.someOtherProperty'
                ),
            ],
            id='enricher',
            output_channel='beanResolveOut',
            input_channel='beanResolveIn'
        ),
        Bean(
            id='someBean',
            choice=[
                ConstructorArg(
                    value_attribute='baz'
                ),
            ],
            class_value='org.springframework.integration.config.xml.EnricherParser3Tests$SomeBean'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans    https://www.springframework.org/schema/beans/spring-beans.xsd    http://www.springframework.org/schema/integration    https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
