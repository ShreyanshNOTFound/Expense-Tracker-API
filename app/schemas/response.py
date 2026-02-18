# importing the modules and files
from pydantic import BaseModel, Field
from uuid import UUID
from typing import Annotated
from app.utils.constants import *
from app.models.enums import *
from datetime import datetime
from app.schemas.request import ExpenseBase, UserBase


class ExpenseOut(ExpenseBase):

    expense_uuid: Annotated[
        UUID,
        Field(
            ...,
            title="Expense UUID",
            description="The UUID (Universally Unique Identifier) of the expense.",
        ),
    ]

    created_at: Annotated[
        datetime,
        Field(
            ...,
            description="The date and time on which the expense was made.",
            examples=[DATETIME],
        ),
    ]

    model_config = {"from_attributes": True}


class UserOut(UserBase):
    user_uuid: Annotated[
        UUID,
        Field(
            ...,
            title="User UUID",
            description="The UUID (Universally Unique Identifier) of the user.",
        ),
    ]

    subscription_status: Annotated[
        SubscriptionStatusType,
        Field(
            ...,
            title="Subscription Status",
            examples=[SUBSCRIPTION_STATUS],
        ),
    ]

    subscription_start_date: Annotated[
        date,
        Field(
            ...,
            title="Subscription Start Date",
            examples=[DATE],
        ),
    ]

    subscription_end_date: Annotated[
        date,
        Field(
            ...,
            title="Subscription End Date",
            examples=[ONE_MONTH_AFTER_DATE],
        ),
    ]
