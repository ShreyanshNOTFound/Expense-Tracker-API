# importing modules and files
from enum import Enum

# all enumerated data types


class CategoryType(str, Enum):
    Education = "Education"
    Entertainment = "Entertainment"
    Food = "Food"
    Health = "Health"
    House_Rent = "House_Rent"
    Other = "Other"
    Personal = "Personal"
    Shopping = "Shopping"
    Subscriptions = "Subscriptions"
    Transport = "Transport"
    Travel = "Travel"
    Utilities = "Utilities"


class TransactionType(str, Enum):
    Online = "Online"
    Offline = "Offline"


class PaymentMethod(str, Enum):
    Cash = "Cash"
    Card = "Card"
    UPI = "UPI"
    Cheque = "Cheque"
    Net_Banking = "Net_Banking"


class ProfessionType(str, Enum):
    Student = "Student"
    Private_Employed = "Private_Employed"
    Govt_Employed = "Govt_Employed"
    Self_Employed = "Self_Employed"
    Business_Owner = "Business_Owner"
    Professional = "Professional"
    Engineer = "Engineer"
    Teacher = "Teacher"
    Healthcare = "Healthcare"
    Artist = "Artist"
    Homemaker = "Homemaker"
    Retired = "Retired"
    Unemployed = "Unemployed"
    Other = "Other"


class SubscriptionStatusType(str, Enum):
    Trial = "Trial"
    Active = "Active"
    Expired = "Expired"


class IncomeRangeType(str, Enum):
    below_10000 = "below_10000"
    range_10000_25000 = "range_10000_25000"
    range_25000_50000 = "range_25000_50000"
    range_50000_100000 = "range_50000_100000"
    above_100000 = "above_100000"
    prefer_not_to_say = "prefer_not_to_say"
