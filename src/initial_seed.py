from .generators import *

employees = []
employees.append(create_new_employee("CEO", Manual_Start=COMPANY_FOUNDED))
employees.append(create_new_employee("CFO", Manual_Start=COMPANY_FOUNDED))
employees.append(create_new_employee("CTO", Manual_Start=COMPANY_FOUNDED))
employees.append(create_new_employee("VP, Software Engineering", Manual_Start=COMPANY_FOUNDED))
employees.append(create_new_employee("VP, Admin", Manual_Start=COMPANY_FOUNDED))
employees.append(create_new_employee("VP, Compliance", Manual_Start=COMPANY_FOUNDED))
employees.append(create_new_employee("VP, Sales", Manual_Start=COMPANY_FOUNDED))

for _ in range(3):
    employees.append(create_new_employee("Sr. Manager, Engineering", Manual_Start=COMPANY_FOUNDED))

for _ in range(4):
    employees.append(create_new_employee("Sr. Manager, Engineering", Manual_Start=COMPANY_FOUNDED))

for _ in range(3):
    employees.append(create_new_employee("Sr. Manager, Admin", Manual_Start=COMPANY_FOUNDED))

for _ in range(3):
    employees.append(create_new_employee("Sr. Manager, Sales", Manual_Start=COMPANY_FOUNDED))

for _ in range(7):
    employees.append(create_new_employee("Manager, Front End Development", Manual_Start=COMPANY_FOUNDED))

for _ in range(7):
    employees.append(create_new_employee("Manager, Back End Development", Manual_Start=COMPANY_FOUNDED))

for _ in range(8):
    employees.append(create_new_employee("Manager, Data Engineering", Manual_Start=COMPANY_FOUNDED))

for _ in range(3):
    employees.append(create_new_employee("Manager, Admin", Manual_Start=COMPANY_FOUNDED))

for _ in range(5):
    employees.append(create_new_employee("Manager, Sales", Manual_Start=COMPANY_FOUNDED))

for _ in range(3):
    employees.append(create_new_employee("Senior Front-End Developer", period=COMPANY_FOUNDED))

for _ in range(3):
    employees.append(create_new_employee("Senior Back-End Developer", period=COMPANY_FOUNDED))

employees.append(create_new_employee("Junior Front-End Developer", period= COMPANY_FOUNDED))
employees.append(create_new_employee("Junior Back-End Developer", period= COMPANY_FOUNDED))

for _ in range(3):
    employees.append(create_new_employee("Secratary", period=COMPANY_FOUNDED))

for _ in range(5):
    employees.append(create_new_employee("Admin Assistant"))

for _ in range(5):
    employees.append(create_new_employee("Software Engineer"))