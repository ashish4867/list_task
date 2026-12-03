tasks=[]
tasks.append(input("Task 1:"))
tasks.append(input("Task 2:"))
tasks.append(input("Task 3:"))
print(tasks)

print(f"You have{len(tasks)} tasks")

task_no=int(input("enter a task no from 1-3:"))
tasks.pop(task_no-1)
print(tasks)