#studentmainproj.py<----------main program
from studentmenu import menu
from studentadd import savesstuddata
from studentviews import getallrecords,getrecord
from studentdelete import deleterecord
from studentupdat import updaterecord
from studentsearch import searchrecord

while(True):
    menu()
    try:
        ch=int(input("enter ur choice:"))
        match(ch):
         case 1:
             savesstuddata()
         case 2:
             getallrecords()
         case 3:
             getrecord()
         case 4:
             deleterecord()
         case 5:
             updaterecord()
         case 6:
             searchrecord()
         case 7:
             print("thx for using this program")
             break

         case _:
             print("ur selection of operation is wrong try again")
    except ValueError:
        print("\tdont,enter alnums,strs,and symbols for choice")