import pandas as pd
from faker import Faker
import random
import datetime
from dataclasses import replace
from uuid import uuid1
from dateutil import relativedelta


from .custom_dataclasses import Client, Employee, Site, Transaction
from .custom_enums import enum_Growth
from .seed import (
    COMPANY_FOUNDED,
    SITE_MAPPER,
    SITES,
    SUB_MAPPER,
    random_job,
    random_subscription,
)
from .utils import convert_rec_to_json

fake = Faker("en_CA")

def create_new_employee(Manual_Role = None, 
                    Manual_Start: datetime.date = None, 
                    Manual_End: datetime.date = None,
                    period: datetime.date = None):
    
    if Manual_Role:
        role = Manual_Role
    else:
        role = random_job()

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

        site = SITES["TORONTO"]
        site.seats_used += 1
    else:
        #array location
        site_item:int = random.randint(0,len(SITE_MAPPER)-1)
        site: Site = SITES[SITE_MAPPER[site_item]]
        site.seats_used += 1
        if site.seats_used >= site.seats:
            SITE_MAPPER.pop(site_item)
        if period:
            start_date = fake.date_between(period, period + relativedelta.relativedelta(months=1, days= -1))
        else:
            start_date = fake.date_between(COMPANY_FOUNDED, datetime.date.today())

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
                  random_subscription().id,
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


def write_items_to_file(file_ref,iter: list):
    iter_item_count = len(iter)
    current_item = 0

    with open(file_ref, "w") as f:
        f.write("[\n")
        for item in iter:
            r = convert_rec_to_json(item)
            current_item += 1
            if current_item < iter_item_count:
                f.write(r + ",\n")
            else:
                #last loop
                f.write(r + "\n")
        f.write("]")

def rand_volume_generator(volume, speed: str):
    if speed == enum_Growth.VERY_SLOW:
        if volume < 50:
            return random.randint(1,5)
        elif volume < 100:
            return random.randint(4,10)
        elif volume < 200:
            return random.randint(10,20)
        else:
            return random.randint(20,30)

    if speed == enum_Growth.SLOW:
        if volume < 50:
            return random.randint(3,10)
        elif volume < 200:
            return random.randint(11,20)
        else:
            return random.randint(20, round(volume * 0.10))
    elif speed == enum_Growth.MEDIUM:
        if volume < 50:
            return random.randint(3,20)
        elif volume < 200:
            return random.randint(20, 60)
        else:
            return random.randint(30, round(volume* 0.3))
    elif speed == enum_Growth.FAST:
        if volume < 100:
            return random.randint(10,50)
        elif volume < 200:
            return random.randint(30,80)
        elif volume < 500:
            return random.randint(70, 300)
        else:
            return random.randint(100, round(volume * 0.3))
    else:
        return 0
    

def month_activity(
        period: datetime.date, 
        employees: list, 
        clients: list, 
        client_growth = enum_Growth.FAST,
        employee_growth = enum_Growth.SLOW,
        employee_attrition = enum_Growth.VERY_SLOW,
        client_attrition = enum_Growth.SLOW,
        print_summary: bool = False
        ):
    emp_volume = len(employees) - 51 # skip senior leadership
    client_volume = len(clients)

    new_employees_count = rand_volume_generator(emp_volume, employee_growth)
    new_clients_count = rand_volume_generator(client_volume , client_growth)
    employee_leave_count = rand_volume_generator(emp_volume, employee_attrition)
    clients_leave_count = rand_volume_generator(client_volume, client_attrition)

    
    new_employees = []
    for _ in range(new_employees_count):
        emp = create_new_employee(period=period)
        new_employees.append(emp)
        employees.append(emp)

    write_items_to_file(f"data/employees/staff-add-{period}.json", new_employees) 

    
    new_clients = []
    for _ in range(new_clients_count):
        client = create_new_client(period = period)
        clients.append(client)
        new_clients.append(client)

    write_items_to_file(f"data/clients/clients-new-{period}.json", new_clients)        

    employees_left = []
    for i in range(employee_leave_count):
        emp_selector: int = random.randint(50, len(employees) - 1)
        try:
            emp: Employee = employees.pop(emp_selector)
        except IndexError:
            raise IndexError(f"index out of bounds: {emp_selector} - {len(employees)}")
        emp.end_date = fake.date_between(period, 
                                            period + relativedelta.relativedelta(months=1, days = -1))
        employees_left.append(emp)

    write_items_to_file(f"data/employees/staff-left-{period}.json",employees_left)

    client_left = []
    for i in range(clients_leave_count):
        #clients leaving is completely random to keep things simple don't remove new clients
        client_index = random.randint(0, len(clients) - 1)
        try:
            c_leave: Client = clients.pop(client_index)
        except IndexError:
            raise IndexError(f"Index Out of bounds: {client_index} clients: {len(clients)}")
        c_leave.updated_on = fake.date_between(period, 
                            period + relativedelta.relativedelta(months=1, days = -1))
        c_leave.current_subscription = None
        client_left.append(c_leave)

    write_items_to_file(f"data/clients/clients-left-{period}.json", client_left)
    write_items_to_file(f"data/employees_snapshot/current-staff-{period}.json", employees)
    write_items_to_file(f"data/client_snapshot/current-clients-{period}.json", clients)

        
    txns = []
    for client in clients:
        t = Transaction(str(uuid1()), client.id,
                        period.replace(day=client.cycle_date),
                        SUB_MAPPER[client.current_subscription].current_price,
                        SUB_MAPPER[client.current_subscription].name,
                        f"{random.randint(0,9999)}".zfill(4),
                        random.choice(["Mastercard","Visa","Amex","PayPal"]))
        txns.append(t)

    write_items_to_file(f"data/transactions/transactions-{period}.json", txns)

    if print_summary:
        print(f"====Company Month End Summary for {period}=====")
        print(f"Clients Added: \t\t\t{len(new_clients)}")
        print(f"Customer Attrition:\t\t{len(client_left)}")
        print(f"Employees Added:\t\t{len(new_employees)} ")
        print(f"Employee Attrition:\t\t{len(employees_left)}")
        print(f"transactions posted:\t\t{len(txns)}")
    return clients, employees
    