
'''# match case
a = int(input("enter food : "))

match a:
   case 1:
      print("pizza")
   case 2:
      print("burger")
   case 3:
      print("momos")
   case 4:
      print("hotdog")
   case 5:
      print("pasta")
   case 6:
      print("noodles")
   case 7:
      print("soup")
   case 8:
      print("taco")
   case 9:
      print("french fries")
   case 10:
      print("sandwich")
   case _:
      print("Invalid choice")'''




'''# while loop

# WAP to print even num bte 1 to R.
R = int(input("enter a number: "))
u = 1

while u <= R:
   if u % 2 == 0:
      print(u)
   u += 1'''


'''# WAP to print odd num bte 1 to U.
U = int(input("enter a number:"))
r = 1

while r <= U:
   if r % 2!=0:
            print(r)
            
   r +=1'''





'''# for loop
syntax--
for variable in iterator/collection:
        body'''




'''range ()
range([start],end ,[step])
[start]-by default - 0(optional)
end - madetory
 
range(20)
range(1,20)
range(1,20,2)'''

'''for u in range(1,20,2):
   print(u)'''

   
'''# wap to print 20 to 1:

for u in range(1,40):
   if u%2==0:
      print(u)'''


'''#wap to print table.
for u in range(1,11):
                  print("21*",u, "=",21*u)'''


'''# wap to print table.
for r in range(1,11):
                  print("18*",r, "=",18*r)'''
      


      
'''# control statement
#jump statement
break-to stop the iteration
continue - to skip iteration
pass - it is a placholder'''

'''u = 1
while u<=10:
       if u==5:
               continue
       print(u)
       u+=1'''
       
         
'''for u in range (1,10):
    if u==5:
            pass

    print(u)'''
'''for r in range (1,20):
    if r==5:
           continue

    print(r)'''


'''# nested loop
u = int(input("enter number"))
for r in range(1,11):
    print(u,"*",r,"=",u*1)'''

'''u1= int(input("enter a num : "))
u2= int(input("enter end number : "))

for u in range(u1,u2+1):
    for r in range(1,11):
        print(u,"*",r,"=",u*r)'''




'''#sqr pattern

for r in range(1,6):
    for j in range (1,5):
        print("*",end=" ")

    print()'''



'''for r in range(1,10):
    for j in range (1,9):
        print("*",end= " ")

    print()'''


'''for r in range(1,6):
    for j in range (r):
        print("*",end= " ")

    print()'''


'''for r in range(6,0,-1):
    for j in range (r):
        print("*",end= " ")

    print()'''



#1. A year is a leap yaer.

'''year = int(input("enter a year: "))


if  ( year % 4 == 0 and year % 100 !=0):
    print(year, "is a leap year")
else:
    print(year, " is not a leap year")'''



'''#2. find the factorial of a number using while loop.

num = int(input("enter number:"))
fact = 1

while num > 0:
    fact *= num
    num -= 1

print ("factorial =", fact);'''



'''#3. count vowels in a string.

text = input("enter a string:")
count = 0

for ch in text.lower():
     if ch in "aeiou":
         count += 1
print("vowels =" ,count)'''



'''#4. find the largest number in a list.

number = [22,12,23,43,55,25,34]

print("largest=", max(number))'''


'''#5. find the smallest number in a list.

number = [12,22,13,33,23,21,28,30]

print("smallest=", min(number))'''


'''#6. count positive,negative and zero values in a list.


number =[5, -3,0,4,-1,0,1,2]
pos = neg = zero = 0

for n in number:
    if n > 0:
        pos += 1
    elif n < 0:
        neg +=1
    else:
        zero += 1

print("positive:", pos)
print("negative:", neg)
print("zero:", zero)'''


'''#7.find the second lergest number in a list.

number =[22,12,23,43,55,25,34]

number.sort()
print("second largest=", number[-2])'''



'''#8. find the all factors of a number.

num = int(input("enter number: "))

for i in range(1, num + 1):
    if num % i == 0:
        print(i)'''


'''#9.count uppercase and lowercase latter.
taxt = input("enter a string:")

upper = lower = 0

for ch in taxt:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    
print("uppercase:", upper)
print("lowercase:",lower)'''


'''#10. remove duplicates from a list.

number =[1,2,2,3,4,4,5]

unique = list(set(number))

print(unique'''



'''#11.  find the frequency of each character in a string.

text =input("enter a string: ")

for ch in set(text):
    print(ch, ":", text.count(ch))'''


'''#12. print numbers divisible by both 3 and 5 from 1 to 100

for i in range (1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print(i)'''



'''a = 10
b = 20
c = a+b'''

'''print("sum of", a , "and", b, "is", c)'''
'''print("sum of", b , "and", a, "is", c)'''



'''# % format'''
'''print("sum of %d and %d  is %d."%(a,b,c))'''
'''print("sum of %d and %d is %d."%(b,a,c))'''

'''#str.format()'''
'''print("sum of {} and {} is {}".format(a,b,c))'''
'''print("sum of {0} and {1} is {2}".format(a,b,c))'''

'''# f string'''
'''print(f"sum of {a} and {b} ")'''
'''name = "python"
age = 17
print(f"My name is {name} and my age is {age}")
print(name)
print(age)'''


'''# methods()
indexing
slicing
CRUD
create
read
update
delete'''
'''name = "python"
print(name[-1])
print(name[-3])
print(name[2])'''


'''S = "my name is python"'''
'''print(S[3])
print(S[5])'''


'''#Slicing

variable[start:end:step]
start - 0
end - length of string
step - 1'''

'''s = "my name is pyhton"
del s
print(s)'''









'''# LIST'''

'''a = [10,20,10,20.3,["python","aiml"],[10,20,30],(5+5j)]'''
'''print(a)'''


'''print(a[5][2])'''
'''print(a[6])'''
'''print(a[4][1][4:0:-1])'''
'''print(a[4][0][5])'''
'''print(a[4][1][4:0:-3])'''


'''#update'''

'''a.append(102)
print(a)'''

'''a.insert(22,23)
print(a'''


'''a[3] = 30'''

'''a.pop()
print(a)'''
'''a.remove(20.3)
print(a)'''


'''del a[3][2]

print(a)'''

'''del a[0:2]
print(a)'''


'''a.clear()
print(a)'''


'''# tuple'''

'''b = (10,20,30,40.5)'''
'''print(b)
print(type(b))'''

'''print(b[0])

print(b[0:3])'''

'''b[1]=25
print(b)'''

'''print(b.count (10))
print(b.count (20))

print(b.index(10))'''

'''for i in range (1,6):
    print(i)'''

'''for i in range (1,6):
    print(i**2)'''












# LOGIC BOX.

'''print("welcome tothe pattern Genetor and number Analyzer!")

while True :
    print("\nselect an option:")
    print("1. \Generate a pattern:")
    print("2. Analyze a range of number:")
    print("3. exit")

    choice = int(input("enter the number your chioce: "))
    
    if choice == 1:
        rows = int(input("enter the number of rows for the pattern:"))

        if rows <= 0:
            print("Invalid row count!")
            break
        
        print("\n[pattern:")
        for i in range(1, rows + 1):
            for j in range(i):
                print("*", end="")
            print()

    elif choice == 2:
        strat = int(input("enter the strat of the range:"))
        end = int(input("enter the end of the range:"))

        if end < strat:
            print("end range must be greter than strat range!")
            continue
                

        total = 0
        for num in range (strat, end + 1):

            if num % 2 == 0:
                print(f"number {num} is even")
                    
            else:
                print(f"number {num} is odd")

                        
            total += num
              
        print(f"\nsum of all number from {strat} to {end} is : {total}")
                    
    elif choice ==3:
        print("exiting the program. Goodbye!")
        break
                
    else:
        print("Invalid choice!")'''



# set- unitque collection data type,key value'''

'''it is mutable
   it is unorder
   it is denoted by {}'''
  
'''indexing
slicing
CRUD
crete
read
update
delete
union
intersection
defference'''



'''s = {10,20,30,40,50," python" ,2.1}
s1 = {60,80,15,70,90}'''
'''print(s)
#print(s1)'''

'''s.add(21)
print(s)'''


'''print(s.update(s1))
print(s)'''

'''s.pop()'''
'''print(s)'''

'''s.remove(2.1)
print(s)'''



'''# dictionary'''
'''it is mutable
it is denoted by {}'''

'''indexing
slicing
CRUD
create
delete'''


'''d ={"id":212,"name":"rupali","age":17}
print(d)

print(d["id":"age"])


d["age"] = 21
print(d)
d["email"] = "rupali@123"
print(d)


d["name"]="rupali@123"
print(d)


d["name"]=1234567890
print(d)'''


'''#print(d.item())
t = (10,20,30)
print(t)

a,b,c=t
print(a)
print(b)
print(c)'''

'''l = [10,20,30,40]
for i in 1:
    print(i)'''
'''for i , k in d.items():
    print(i,k)'''

'''print(d)

print(d.get("email"))'''

# write a python program to print number from 1 to 10.
'''a =[]
for i in range(1,11):
     a.append(i)

print(a)


u =[]
for r in range(1,21):
    u.append(r)

print(u)

a = [ i for i in range(1,11)]
print(a)

for i in range (1,11):
    print(i)

for r in range (1,21):
    print(r)'''

# create a list of even number from 1 to 100.

'''for i in range (1,51):
    if i%2==0:
        print(i)

for i in range (1,100):
    if i%2==0:
        print(i)'''

# create a list of odd number from 1 to 100.

'''for i in range (1,100):
    if i%2!=0:
        print(i)

for r in range (1,21):
    if r%2!=0:
        print(r)'''

'''u =[r for r in range(1,51) if r%2!=0]
print(u)
r =[ u for u in range (1,51) if u%2!=0]
print(r)'''


# create a list of squares of number from 1 to 100.

'''[for r in range (1,21):
    print(r**2)

for u in range (1,18):
    print(u**2)'''
'''u = [ u**2 for u in range (1,18)]
print(u)'''


#convert all world in the list to uppercase.

'''a = ['a','b','c','d','e']
for i in a:
    print(i.upper())

 = ['r','u','p','a','l','i']
for r in u:
    print(r.upper())'''


#add 10 to each number in the given list and create a new list.


'''u = [1,2,3,4,5,6,7,8,9,0]
for r in u:
    print(r+1000)

u = [r+1000 for r in range (1,101)]
print(u)'''



#project
print("~~~~~WELCOM TO THE LIBRARY MANAGEMENT SYSTEM~~~~~")
books = {}

def add_book():
    book_id = input("enter book ID: ")
    name = input("enter book name: ")
    author = input("enter aunthor name: ")            
    price = float(input("enter price: "))
    quantity = int(input("enter quantity: "))

    books[book_id] = {
        "name": name,
        "author": author,
        "price": price,
        "quantity": quantity
    }

    print("book added successfully!")

def display_books():
    if not books:
        print("no books available. ")
    else:
        print("\n---all books ---")
        for book_id, details in books. items():
            print(f"""
           id: {book_id}
           name:{details['name']}
           author: {details['author']}
           price:{details['price']}
           quantity:{details['quantity']}""")

def search_book():
    book_id = input("enter book id to search: ")
    if book_id in books :
        print(books[book_id])
    else:
        print("book not found.")

def update_book():
    book_id = input("enter book id to update: ")

    if book_id in books:
        books[book_id]["quantity"]= int(input("enter new quantity:"))
        print("book updated succefully!")
    else:
        print("book not found.")
def delete_book():
    book_id = input("enter book id to delete:")
    if book_id in books:
        del books[book_id]
        print("book deleted sucessfully!")
    else:
        print("book not found.")

def display_authors():
    authors = set()
    for book in books. values():
        authors.add(book["author"])

        print("\nauthors:")
        for author in authors:
            print(author)

while True:
    print("\n===== library management system =====")
    print("1. add book")
    print("2. display all books")
    print("3. search book")
    print("4. update book")
    print("5. delete book")
    print("6. display authors")
    print("7. exit")


    choice = input("enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        display_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        update_book()
    elif choice == "5":
        delete_book()
    elif choice == "6":
        display_authors()
    elif choice == "7":
        print("thank you for using library management system!")
        break
    else:
        print("Invalid choice!")

# (TNRN)
# (TSRN)
# (TNRS)
# (TSRS)

# (TNRN)
'''print (dir(__builtins__))'''

#1.(TNRN)

'''def add():
    a = int(input("enter a number!"))
    b = int(input("enter 2nd number!"))
    print(a+b)
print(add())

def add():
    a = int(input("enter a number!"))
    b = int(input("enter 2nd number!"))
    print(a-b)
print(add())'''

#2. (TSRN)

'''def add(a,b):
    print(a+b)
    add(21,18)
    add(15,31)
    
print(add())'''


#3. (TNRS)

'''def add():
    a=3
    b=5
    return a+b
print (add())

def add():
    a= 21
    b= 18
    return a+b
print (add()) '''

#4. (TSRS)

'''def sub(a,b):
    return a-b
print (sub(10,5))



def sub(a,b):
    return a-b
print (sub(20395,20000))'''


#1.position argument.
#2.default argument. 
#3.keyword argument.
#4.variable-length argument.

#1. position argument.
#2. default argument.

'''def get__fruit(a,b):
    return

print get_fruit("apple"))                                                                                                     
print get_fruit("apple", "mango"))'''


#3.arbitrary argument.

'''def add(*args):
    print(args)
add("apple","mango")

print (add(10,20,30,40))'''


#keyword argument

'''def fruit(a):
    print(a)

fruit ("apple","mango","kivy")
fruit()'''


'''def fruit(*b,**a):
    print(a)
    
fruit(10,20,30,40)
fruit()

def fruit(**a):
    print(b)

fruit(10,20,30,40)
fruit()'''



# doc

'''1== [1,2,3]
print(help(1))

def add (a,b):
    this Function return add of two value
    return a+b

print (add__doc__)
a;number
b:number
-------
      return
a+b:number'''



# RECURSION

'''def main():
   print("python")
   main()

main()

def main():
    print("python")
    
main()'''


'''def calculator():
    a=int(input("enter a number"))
    b=int(input("enter 2nd number"))
    print ("sum:",a+b)
    calculator()


calculator()'''

'''def  calculator(n):
    if n==5:
        print("program a running")
        return
    
    print ("program closed")

num = int(input("enter a number: "))
calculator(num)'''

#ANANYMOUS|LAMBDA FUNCTION

'''lambda arguments:expression

def add(a,b):
    print(a+b)

add(2,5)

def add(a,b):
    print(a*b)

add(21,18)'''

'''x= lambda a,b:a+b

print(x(10,23))


x= lambda a,b:a*b

print(x(2100,1800))

x= lambda a,b:a-b

print(x(15,31))

x=lambda n:n*n
print(x(5))

x= lambda n:n*n
print(x(21))


x = "python"

y = lambda x:x.upper()
print(y(x))

x = "rupali"

y = lambda x:x.upper()
print(y(x))'''


# GLOBLE KEYWORD
#LOCAL KEYWORD

'''college ="RU college"

def student():
    print(college)
student()

def teacher():
    print(college)
teacher()

def student():
    college = "RU college"
    print(college)

student()


def teacher():
    college = "RU college"
    print(college)

teacher()'''

# RETURN MULTIPLE VALUE

'''def calc(a,b):
    return a+b
    return a-b
    return a*b

print (calc(21,18))'''


#using....
'''list
tuple
set
dict

def calc(a,b):
    return [a+b,a-b,a*b]

print (calc(1,2))

def calc(a,b):
    return {a-b,a*b,a+b}

print (calc(2,1))

def calc (a,b):
    return(a+b,a*b,a-b)

print (calc(21,18))'''



#PROJECT
# student data organizer

'''students ={}

def add_student():
    sid = input("student id:")
    name = input("name:")
    age = input("age:")
    grade = input("grade:")
    dob = input("dob:")
    subjects = input ("subjects (comma separated): ").split(",")

    students[sid] = {"name": name,"age":age,"grade":grade,"dob":dob,"subjects":subjects}
    print("student added!")

def display():
    if not students:
        print("no records found")
    else:
        for sid, data in students. items():
            print("\nstudent id:",sid)
            for key, value in data. items():
                if key == "subject":
                    print(key,":", ",".joint(value))
                else:
                    print(key, ":", value)
def update():
    sid = input("enter students id: ")
    if sid in students:
        students[sid]["name"] = input("new name:")
        print("updated successfully")
    else:
        print("student not found")
        

def delete():
    sid = input("enter student id:")
    if sid in students:
        del students[sid]
        print("deleted successfully")
    else:
        print("student not found")

def subject():
    s = set()
    for data in students.values():
        for sub in data ["subject"]:
            s.add(sub.strip())
        print("subject offered:",s)


while True:
    print("\n===== student data organizer ===== ")
    print("1. add student")
    print("2. display all student")
    print("3. update student")
    print("4. delete student")
    print("5. display subjects offered")
    print("6. exit")

    ch = input("enter choice:")

    if ch == "1":
        add_student()
    elif ch == "2":
        display()
    elif ch == "3":
        update()
    elif ch == "4":
        delete()
    elif ch == "5":
        subject()
    elif ch == "6":
        print("thank you ")
        break
    else:
        print("invalid choice")'''




        
    
                                                        








          






    






          
            


        
    
    
    






        








    







                                                      
                        

                             
                                 



























