# importing the modules
from datetime import datetime, date, timedelta

CATEGORIES = [
    "Education",
    "Entertainment",
    "Food",
    "Health",
    "House_Rent",
    "Other",
    "Personal",
    "Shopping",
    "Subscriptions",
    "Transport",
    "Travel",
    "Utilities",
]

PROFESSIONS = [
    "Student",
    "Private_Employed",
    "Govt_Employed",
    "Self_Employed",
    "Business_Owner",
    "Professional",
    "Engineer",
    "Teacher",
    "Healthcare",
    "Artist",
    "Homemaker",
    "Retired",
    "Unemployed",
    "Other",
]

INCOME_RANGES = [
    "below_10000",
    "10000_25000",
    "25000_50000",
    "50000_100000",
    "above_100000",
    "prefer_not_to_say",
]

TRANSACTION_TYPES = ["Offline", "Online"]

PAYMENT_METHODS = ["Card", "Cash", "Cheque", "Net_Banking", "UPI"]

SUBSCRIPTION_STATUS = ["Trial", "Active", "Expired"]

DATETIME = datetime.now()
DATE = date.today()
ONE_MONTH_AFTER_DATE = DATE + timedelta(days=30)
