# importing the modules and files
from pydantic import BaseModel, Field, field_validator
from typing import Annotated, Literal, Optional
import re
from app.utils.validators import date_validator

# building the Exponse model class
class Expense_Validator(BaseModel):
    amount: Annotated[
        Optional[int],
        Field(
            None,
            title="Amount",
            description="The amount of money spent in a single transaction (in ₹).",
            examples=[1999],
            gt=0,
        ),
    ]
    category: Annotated[
        Optional[
            Literal[
                "Food",
                "Travel",
                "Education",
                "Health",
                "Shopping",
                "Subscriptions",
                "Utilities",
                "Entertainment",
                "Personal",
                "Other",
            ]
        ],
        Field(
            None,
            title="Category",
            description="The category under the which the expense is classified, such as food, travel, or utilities.",
            examples=["Food", "Travel", "Education"],
        ),
    ]
    description: Annotated[
        Optional[str],
        Field(
            None,
            title="Description",
            description="An optional short note describing the purpose of the expense.",
        ),
    ]
    date: Annotated[
        Optional[str],
        Field(
            None,
            title="Date",
            description="The date on which the exepense was made.",
            examples=["2025-12-29", "2025 12 29", "2025/12/29"],
        ),
    ]

    # removing special separator from our string date
    @field_validator("date")
    @classmethod
    def normalize_date(cls, date: str) -> str:
        return date_validator(date)


    # removing leading and trailing spaces and capitalizing(the first letter) our category
    @field_validator("category")
    @classmethod
    def normalize_category(cls, category: str) -> str:
        return category.strip().title()

