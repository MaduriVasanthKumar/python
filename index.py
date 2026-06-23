emp={"employee_id":"101","name":"vasanth","age":"21","department":"pythondeveloper"}
#output as readable
print(emp)
#curd operations
#to add
emp.update({"employee_id2":"102"})
print(emp)
#modify
emp["employee_id"]=103
print(emp)
#delete
emp.pop("employee_id")
print(emp)






