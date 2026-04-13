# #empty dictionary which will store names and marks
# student={}
# #viariable for all sum marks
# total=0
# #how many times you will enter students
# for i in range(5):
# #for entering name and marks
#     name=input("name:")
#     mark=float(input(" mark:"))
# #adding name and mark into a dictionary
#     students={name :mark}
#     print(students)
# #adding total mark of the marks
#     total +=mark
# #calculating average
# print("class average:",total/(mark))  
# 
# 
# 
  
# while True:
#     mark=float(input("mark:"))
#     if 0<=mark <=100:
#      break
#     else:
#         print("unkown number")
student=""
highest =0
for name in student:
    if name>highest:
        highest= student
        student=name
print('highest student:',student)

