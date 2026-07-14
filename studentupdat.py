#studantupdat.py<---------file name and module name
import pickle
from studentadd import validation,InvalidNamaeError,ZeroLengthError,SpaceNameError
def updaterecord():
    try:
        with open("NIT.data","rb") as rp:
            records=list()
            while(True):
                try:
                    record=pickle.load(rp)
                    records.append(record)
                except EOFError:
                    break
    except FileNotFoundError:
        print("file does not exist")
    #out-off with open() as indentation
    #accept the student number for updating sname nad marks
    try:
        sno=int(input("enter student number to update the record:"))
        found=False
        for i in range(len(records)):
            if(records[i][0]==sno):
                recno=i
                #records[i][1]=input(enter new name for updating its old name:")
                #records[i][2]=input("enter new marks for updating its old name:")
                found=True
                break
        if (found):
            records[recno][1]=validation(input("enter new name for updating old name:"))
            records[recno][2]=float(input("enter nwe marks fo updating old marks:"))
            with open("NIT.data","wb") as fp:
                for record in records:
                    pickle.dump(record,fp)
            print("student record updated successfully")
        else:
            print("record does not exist")
    except ValueError:
        print("dont enter alnums,strs,and symbols for sno,marks")
    except InvalidNamaeError:
        print("invalid name---try again")
    except ZeroLengthError:
        print("try  to enter ur name:")
    except SpaceNameError:
        print("dont enter space for ur name-----try again")



