import pandas as pd
from faker import Faker
import random
import datetime
from dataclasses import dataclass, fields, replace
from uuid import uuid1
from dateutil import relativedelta
import json
from enum import Enum

fake = Faker("en_CA")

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

COMPANY_FOUNDED = datetime.date(2020,11,1)

jobs = ["Junior FrontEnd Developer", "Senior Front-End Developer", 
        "Data Architect", "Software Architect", "Junior Data Engineer",
        "Data Engineer","Senior Data Engineer", "Agile Coach", "Marketing Engineer",
        "Forward Deployed Engineer", "Sales Representative", "Junior Back-End Developer",
        "Senior Back-End Developer", "Dev/Ops Engineer", "Platform Architect", 
        "Secretary", "Admin Assistant", "Software Engineer", "Audit Advisor", 
        "Compliance Advisor"]

sites = {"TORONTO": Site(str(uuid1()),"TORONTO", "Head Office",
         "Toronto", "100 King St W, Toronto", 
         1000, 8,0 ),
         "MONTREAL": Site(str(uuid1()),"MONTREAL", "Montreal Office",
                  "Montreal Office",
                  "110 Notre-Dame Street West, Montreal, QC",
                  700,5, 0),
        "CALGARY": Site(str(uuid1()),"CALGARY", "Calgary Office",
                  "Calgary Office",
                  "101 9 Ave SW, Calgary, AB",
                  350,3, 0),
        "MONCTON": Site(str(uuid1()),"MONCTON", "Moncton DR Office",
                  "Moncton Backup", "150 Canada St, Moncton, NB",
                   150,2, 0 )
        }
site_mapper = ["TORONTO","MONTREAL","CALGARY","MONCTON"]

subscriptions = [Subscription(str(uuid1()), "Basic", 9.99, "Basic Subscription to our streaming platform 1 User only"),
                 Subscription(str(uuid1()), "Couple", 13.99, "Subscription plan which includes 2 profiles"),
                 Subscription(str(uuid1()), "Family", 18.99, "Subscription plan for up to 5 users"),
                 Subscription(str(uuid1()), "Premium", 17.99, "Subscription with higher quality video"),
                 Subscription(str(uuid1()), "Premium_Family", 22.99, "Subscription plan with premium video for up to 5 users."),
                 ]
sub_mapper = {
    subscriptions[0].id: subscriptions[0],
    subscriptions[1].id: subscriptions[1],
    subscriptions[2].id: subscriptions[2],
    subscriptions[3].id: subscriptions[3],
    subscriptions[4].id: subscriptions[4],
}
sub_selector = {
    0: subscriptions[0],1: subscriptions[0],2: subscriptions[0],
    3: subscriptions[0],4: subscriptions[0],5: subscriptions[0],
    6: subscriptions[0],7: subscriptions[0],8: subscriptions[0],
    9: subscriptions[0],10: subscriptions[0],11: subscriptions[1],
    12: subscriptions[1],13: subscriptions[1],14: subscriptions[2],
    15: subscriptions[2],16: subscriptions[2],17: subscriptions[2],
    18: subscriptions[3],19: subscriptions[3],20: subscriptions[3],
    21: subscriptions[3],22: subscriptions[3],23: subscriptions[4],
    24: subscriptions[4],25: subscriptions[4]
}

def convert_rec_to_json(rec):
    r = replace(rec)
    for field in fields(r):
        f = r.__dict__[field.name]
        if str(f)[8:17] == '__main__.':
            try:
                r.__dict__[field.name] = f.id
            except:
                r.__dict__[field.name] = str(f)
        if type(f) in ['int', 'float']:
            next
        else:
            r.__dict__[field.name] = str(f)
    return json.dumps(r.__dict__)




def create_new_employee(Manual_Role = None, 
                    Manual_Start: datetime.date = None, 
                    Manual_End: datetime.date = None,
                    period: datetime.date = None):
    
    if Manual_Role:
        role = Manual_Role
    else:
        role = random.choice(jobs)

    dob = fake.date_of_birth(minimum_age=18, maximum_age=65)
    
    if Manual_Role:
        if Manual_End:
            end_date = Manual_End
        else: 
            end_date = None

        if Manual_Start:
            start_date = Manual_Start
        else:
            start_date = COMPANY_FOUNDED

        site = sites["TORONTO"]
        site.seats_used += 1
    else:
        #array location
        site_item:int = random.randint(0,len(site_mapper)-1)
        site: Site = sites[site_mapper[site_item]]
        site.seats_used += 1
        if site.seats_used >= site.seats:
            site_mapper.pop(site_item)
        if period:
            start_date = fake.date_between(period, period + relativedelta.relativedelta(months=1, days= -1))
        else:
            start_date = fake.date_between(COMPANY_FOUNDED, datetime.date.today())

        end_date = fake.date_between(start_date, start_date + datetime.timedelta(days=30*365))

        if end_date >= datetime.date.today() - datetime.timedelta(days= 3):
            end_date = None
        
    e = Employee(        
    id = str(uuid1()),
    name = f"{fake.first_name()} {fake.last_name()}",
    employee_id= str(uuid1()),
    address = fake.address(),
    start_date = start_date,
    end_date = end_date,
    date_of_birth = dob,
    site = site.id,
    role = role)

    return e

def employee_update(id: str, 
                    emp_list: list,
                    event_date: datetime.date,
                    change_type: str,
                    update_value: str):
    e: Employee = emp_list[id]
    if change_type == "leave":
        e.end_date = event_date
        return "Updated"
    
    e2: Employee = replace(emp_list[id])
    e.end_date = event_date - datetime.timedelta(days = 1)

    e2.start_date = event_date
    e2.id = uuid1()
    if change_type == "role":
        e2.role = update_value
    elif change_type == "site":
        e2.site == "site"
    return "Updated"

def create_new_client(period) -> Client:
    date_change = fake.date_between(period, period + relativedelta.relativedelta(months = 1, days= -1))
    return Client(str(uuid1()), 
                  fake.name(), 
                  fake.address(),
                  date_change,
                  sub_selector[random.randint(0,25)].id,
                  random.choice([1,5,15,20,27]),
                  date_change)


def create_transaction(client: Client, period: datetime.date) -> list:
    #Creates a list of transactions between the date the customer started
    #if the customer just signed up then there are no transactions yet
    #switching to an append writer instead of keeping a list to reduce RAM usage
    # tkns = []
    
    if client.customer_since <= datetime.date.today() - datetime.timedelta(days=30) and client.current_subscription:

        dt = client.customer_since.replace(day=client.cycle_date) + relativedelta.relativedelta(month=1)
        
        while dt < datetime.date.today():
            with open(f"data/transactions/transactions_{dt.strftime("%m_%Y")}.json", "a") as f:
                t = Transaction(uuid1(), client.id, dt,client.current_subscription.id,
                                        client.current_subscription.name,
                                        f"{random.randint(0,9999)}".zfill(4),
                                        random.choice(["Mastercard","Visa","Amex","PayPal"]))
                f.write(convert_rec_to_json(t)+ ",\n")
            dt = dt.replace(day=client.cycle_date) + relativedelta.relativedelta(months=1)
    return "success"