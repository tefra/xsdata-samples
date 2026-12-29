from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.beans import Property


obj = Beans(
    choice=[
        Bean(
            id='taskScheduler',
            choice=[
                Property(
                    name='phase',
                    value_attribute='1073741823'
                ),
            ],
            class_value='org.springframework.scheduling.concurrent.ThreadPoolTaskScheduler'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans            https://www.springframework.org/schema/beans/spring-beans.xsd            http://www.springframework.org/schema/integration            https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
