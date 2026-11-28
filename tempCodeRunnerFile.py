import csv
import random
#three different class for different object like room ,complain,student
#CSV FILES+CLASS+OBJECT
class room:
     def add (self,room,total,occup=0):#default attribute
         with open("room.csv","a",newline='') as f:#it will just append data at last
             w=csv.writer(f)       
             p=[room,total,occup]#this line is appended at last of csv file
             w.writerow(p)#p will appended at last
     def emptyRoom(self):#during semester end
             room1=[] #room1 used to change occupancy to 0
             room2=[]#change  student data to empty
             with open("room.csv","r",newline='') as f:
                  w=csv.DictReader(f)
                  for row in w:#loop doing occupied bed=0
                       row["occupied_beds"]=0 #all row occupied become 0 and store in rooom1 in same formate as csv file
                       room1.append(row)#all row in list formate appending inside room1 that make 2d list pointer reaches at end
             with open("room.csv","w",newline="") as f:#this part willrefil whole room1 data
                  fieldnames = ["room_id", "total_beds", "occupied_beds"]#this partt declare fieldnames
                  writer = csv.DictWriter(f, fieldnames=fieldnames)
                  writer.writeheader()#explain csv which part is header
                  writer.writerows(room1)#all updated data will store again from begning
             with open("student.csv","w",newline="") as f: #this part empty all student data csv file
                  fieldnames = ["id", "name", "department", "year", "phone", "roomNo"] #declare a csv fieldnames
                  writer = csv.DictWriter(f, fieldnames=fieldnames)
                  writer.writeheader()
                  writer.writerows(room2)#room2 list aded
            
            
class student:
    def retriveRoomNo(self):# retrive room no +adding occupied bed
         room1=[]# DICTIONARY INSIDE LIST
         with open("room.csv", "r", newline="") as file:
          p=0
          roomNO='None'
          reader = csv.DictReader(file)
          for row in reader:
            if int(row["occupied_beds"]) < int(row["total_beds"]) and p==0: #there is any bed not occupied then occupied it
               row["occupied_beds"] = str(int(row["occupied_beds"]) + 1)
               p=1
               roomNO=row["room_id"]
            room1.append(row)#storing  all data in room1
         with open("room.csv","w",newline="") as f:#write data in room again
                  fieldnames = ["room_id", "total_beds", "occupied_beds"]
                  writer = csv.DictWriter(f, fieldnames=fieldnames)
                  writer.writeheader()
                  writer.writerows(room1)
         return roomNO #return roomNo 
    def addStudent(self,id,name,department,year,phone):#add one student room get from retrive
         a1=self.retriveRoomNo()
         with open("student.csv","a",newline='') as f:
             w=csv.writer(f)       
             p=[id,name,department,year,phone,a1]
             w.writerow(p)
    def changeRoom(self,id1,id2):
           room1=[]
           room2=[]
           with open("student.csv","r",newline='') as f:#we first founnd room no.
                  w=csv.DictReader(f)
                  r1=""
                  r2=""
                  for row in w:
                       if row['id']==id1:
                          r1=row['roomNo']
                       elif row['id']==id2:
                            r2=row['roomNo']
                       room1.append(row)#all data store in rooom1 then we travrse through the room1
                  for row in room1:#exchange their room no and store all data in room2
                       if row['id']==id1:
                          row['roomNo']=r2
                       elif row['id']==id2:
                            row['roomNo']=r1
                       room2.append(row)
           with open("student.csv","w",newline="") as f:# rewriiting whole csv file through room2
                  fieldnames = ["id", "name", "department", "year", "phone", "roomNo"]
                  writer = csv.DictWriter(f, fieldnames=fieldnames)#DICTIONARY USE
                  writer.writeheader()
                  writer.writerows(room2)
class complain:#use of RANDOM+TYPECAST+LAMADA
     def complainId(self,roomNo):
          a1=random.randint(100,999)#it will generate last part of compalin id
          a1=str(a1)#typecasting
          add = lambda roomNo1, a2: roomNo + a1 #do concatination on calling lamada
          complain_id = add(roomNo,a1)# caaling lamda
          return complain_id

     def complain1(self,roomNo,complainMess):
          a1=self.complainId(roomNo)
          with open("complain.csv","a",newline='') as f:#csv file on append mode to add complain at last
             w=csv.writer(f)      #append at last without deleting the main content before 
             p=[a1,roomNo,complainMess]
             w.writerow(p)
          return a1         #return compain_id
while True: #if -else,elif used  + while loop
     print("Type 1 to add a room")
     print("Type 2 to add a student")
     print("Type 3 to empty full rooms(sem end)")
     print("Type 4 to change rooms")
     print("Type 5 to complain about room")
     print("Type 6 to exit")  
     input1=int(input())
     if input1==1:
          print("Enter roomNo:")
          roomNo=input()
          print("Enter total NO. of bed")
          total=input()
          obj1=room()
          obj1.add(roomNo,total)
          print("----Room Aded Sucessfully----")
          print()
          print()
     elif input1==2:
          print("Enter student_id:")
          student_id=input()
          print("Enter Name:")
          name=input()
          print("Enter Department:")
          dep=input()
          print("Enter year")
          year=int(input())
          print("Enter PhoneNo.")
          phone=input()
          obj1=student()
          obj1.addStudent(student_id,name,dep,year,phone)
          print("----Student Aded Sucessfully----")
          print()
          print()
     elif input1==3:
          obj1=room()
          obj1.emptyRoom()
          print("----NEW SEMESTER STARTED----")
          print()
          print()
     elif input1==4:
           print("Enter student1_id:")
           student_id=input()
           print("Enter student2_id:")
           student_id1=input()
           obj1=student()
           obj1.changeRoom(student_id,student_id1)
           print("----Student Room Changed Sucessfully----")
           print()
           print()
     elif input1==5:
          print("Enter roomNo:")
          roomNo=input()
          print("Enter Complain Briefly:")
          mess=input()
          obj1=complain()
          a1=obj1.complain1(roomNo,mess)
          print(f"---complain_id={a1}---")#formatted string+a1=complain_id
          print("----Complain Register  Sucessfully----")
          print()
          print()
     elif input1==6:
          break
     else:
          print("----please type valid Number---")
          print()
          print()
     
print("------Student managment System Closed------")
          
          
