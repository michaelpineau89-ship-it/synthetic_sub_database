from dataclasses import dataclass
import datetime

@dataclass
class Site:
    id: str
    location_id: str
    location_name: str
    alias: str
    location_physical_address: str
    seats: int
    floors: list
    seats_used: int
    

@dataclass
class Employee:
    id: str
    start_date: datetime.date
    end_date: datetime.date
    employee_id: str
    name: str
    role: str
    date_of_birth: str
    address: str
    site: str

@dataclass
class Client:
    id: str
    name: str
    address: str
    customer_since: datetime.date
    current_subscription: str
    cycle_date: int
    updated_on: datetime.date

@dataclass
class Transaction:
    id: str
    client_id: str
    transaction_date: datetime.date
    transaction_amount: float
    transaction_description: str
    auth_code: int
    card_type: str

@dataclass
class Subscription:
    id: str
    name: str
    current_price: float
    description: str
