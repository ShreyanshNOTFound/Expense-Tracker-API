# importing the modules and files
from pydantic import BaseModel, Field, field_validator, computed_field, EmailStr
from typing import Annotated, Optional
from app.utils.constants import *
from app.models.enums import *


# normalize strings: trim + title Case
def _normalize_title(v: object) -> object:
    if v is None:
        return None
    if isinstance(v, str):
        s = v.strip()
        return s.title() if s else s
    return v

# normalize strings: trim + title Case
def _normalize_trim(v: object) -> object:
    if v is None:
        return None
    if isinstance(v, str):
        s = v.strip()
    return v


class ExpenseBase(BaseModel):
    amount: Annotated[
        int,
        Field(
            ...,
            title="Amount",
            description="The amount of money spent in a single transaction (in ₹).",
            examples=[1999],
            gt=0,
        ),
    ]

    category: Annotated[
        CategoryType,
        Field(
            ...,
            title="Category",
            description="The category under the which the expense is classified, such as food, travel, or utilities.",
            examples=CATEGORIES,
        ),
    ]

    description: Annotated[
        Optional[str],
        Field(
            None,
            title="Description",
            description="An optional short note describing the purpose of the expense.",
            examples=["Python Course on Udemy."],
        ),
    ]

    merchant_name: Annotated[
        Optional[str],
        Field(
            None,
            title="Merchant Name",
            description="The name of the merchant or service provider to whom the expense was paid.",
            examples=["Udemy"],
        ),
    ]

    transaction_type: Annotated[
        TransactionType,
        Field(
            ...,
            title="Transaction Type",
            description="The type of transaction to which the expense belongs, such as online or offline.",
            examples=TRANSACTION_TYPES,
        ),
    ]

    payment_method: Annotated[
        PaymentMethod,
        Field(
            ...,
            title="Payment Method",
            description="The mode through which the transaction is made.",
            examples=PAYMENT_METHODS,
        ),
    ]


class ExpenseIn(ExpenseBase):

    @field_validator(
        "category", "transaction_type", "payment_method", "merchant_name", mode="before"
    )
    @classmethod
    def normalize_strings(cls, v):
        return _normalize_title(v)


class UpdateExpenseIn(BaseModel):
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

    created_at: Annotated[
        Optional[date],
        Field(
            None,
            description="The date and time on which the expense was made.",
            examples=[DATE],
        ),
    ]

    category: Annotated[
        Optional[CategoryType],
        Field(
            None,
            title="Category",
            description="The category under the which the expense is classified, such as food, travel, or utilities.",
            examples=CATEGORIES,
        ),
    ]

    description: Annotated[
        Optional[str],
        Field(
            None,
            title="Description",
            description="An optional short note describing the purpose of the expense.",
            examples=["Python Course on Udemy."],
        ),
    ]

    merchant_name: Annotated[
        Optional[str],
        Field(
            None,
            title="Merchant Name",
            description="The name of the merchant or service provider to whom the expense was paid.",
            examples=["Udemy"],
        ),
    ]

    transaction_type: Annotated[
        Optional[TransactionType],
        Field(
            ...,
            title="Transaction Type",
            description="The type of transaction to which the expense belongs, such as online or offline.",
            examples=TRANSACTION_TYPES,
        ),
    ]

    payment_method: Annotated[
        Optional[PaymentMethod],
        Field(
            ...,
            title="Payment Method",
            description="The mode through which the transaction is made.",
            examples=PAYMENT_METHODS,
        ),
    ]

    @field_validator(
        "category", "transaction_type", "payment_method", "merchant_name", mode="before"
    )
    @classmethod
    def normalize_strings(cls, v):
        return _normalize_title(v)


class UserBase(BaseModel):
    email: Annotated[
        EmailStr,
        Field(
            ...,
            title="Email",
            description="The unique email address used to identify and authenticate the user.",
            examples=["abc@gmail.com"],
        ),
    ]

    full_name: Annotated[
        Optional[str],
        Field(
            None,
            title="Full Name",
            description="The complete legal name of the user.",
            examples=["Shreyansh Kumar"],
        ),
    ]

    dob: Annotated[
        Optional[date],
        Field(
            None,
            title="DOB",
            description="The user’s birth date used for age verification and record purposes.",
            examples=[date(2009, 11, 15)],
        ),
    ]
    profession: Annotated[
        Optional[ProfessionType],
        Field(
            None,
            title="Profession",
            description="The user’s current occupation or field of work.",
            examples=PROFESSIONS,
        ),
    ]
    city: Annotated[
        Optional[str],
        Field(
            None,
            title="City",
            description="The name of the city in which the user primarily resides.",
            examples=["Hajipur"],
        ),
    ]
    state: Annotated[
        Optional[str],
        Field(
            None,
            title="State",
            description="The name of the state or administrative region in which the user primarily resides.",
            examples=["Bihar"],
        ),
    ]
    country: Annotated[
        Optional[str],
        Field(
            "India",
            title="Country",
            description="The name of the country in which the user primarily resides.",
            examples=["India"],
        ),
    ]
    income_range: Annotated[
        Optional[IncomeRangeType],
        Field(
            None,
            title="Income Range",
            description="The approximate monthly income category of the user, represented as a predefined range for privacy-preserving segmentation.",
            examples=INCOME_RANGES,
        ),
    ]


class UserIn(UserBase):

    password: Annotated[
        str,
        Field(
            ...,
            title="Password",
            description="The confidential credential used to securely verify the user's identity.",
            examples=["mypassword@3401"],
        ),
    ]

    @field_validator(
        "full_name", "profession", "city", "state", "country", mode="before"
    )
    @classmethod
    def normalize_strings(cls, v):
        return _normalize_title(v)
    
    @field_validator(
        "email", "password", mode="before"
    )
    @classmethod
    def normalize_email_password(cls, v):
        return _normalize_trim(v)

    @computed_field
    @property
    def subscription_status(self) -> str:
        return "Trial"

    @computed_field
    @property
    def subscription_start_date(self) -> date:
        return DATE

    @computed_field
    @property
    def subscription_end_date(self) -> date:
        return ONE_MONTH_AFTER_DATE
    
    
class UpdateUserIn(UserBase):
    email: Annotated[
        Optional[EmailStr],
        Field(
            None,
            title="Email",
            description="The unique email address used to identify and authenticate the user.",
            examples=["abc@gmail.com"],
        ),
    ]
    
    password: Annotated[
        Optional[str],
        Field(
            None,
            title="Password",
            description="The confidential credential used to securely verify the user's identity.",
            examples=["mypassword@3401"],
        ),
    ]
    
    @field_validator(
        "full_name", "profession", "city", "state", "country", mode="before"
    )
    @classmethod
    def normalize_strings(cls, v):
        return _normalize_title(v)
    
    @field_validator(
        "email", "password", mode="before"
    )
    @classmethod
    def normalize_email_password(cls, v):
        return _normalize_trim(v)