#studentadd.py<---------------file name and module name
import pickle

class InvalidNamaeError(Exception):pass
class ZeroLengthError( BaseException):pass
class SpaceNameError(Exception):pass
#code for validation of name
def validation(name):
    if(len(name)==0):
        raise ZeroLengthError
    elif (name.isspace()):
        raise SpaceNameError
    else:
        words=name.split()
        res=True
        for word in words:
            if(not word.isalpha()):
                res=False
                break
            if(res):
                return name
            else:
                raise InvalidNamaeError
def  savesstuddata():
    with open("NIT.data","ab") as fp:
        try:
            #read the student data from kbd
            print("================")
            sno=int(input("enter student number"))
            sname=validation(input("enter student name:"))
            marks=float(input("enter student marks"))
            print("----------------------------")
            #create an empty list for placing student vals
            lst=[]
            lst.append(sno)
            lst.append(sname)
            lst.append(marks)
            #check whether the sno already exist or not
            if( not verify(sno)):
                pickle.dump(lst,fp)
                print("student data saved in a file successfully")
            else:
                print("{} is already exist-------try next".format(sno))
                print("====================================")
        except ValueError:
            print("\tdont enter Alnums,strs and symbols for sno and marks")
        except InvalidNamaeError:
            print("\t dont enter invalid name-----try again")
        except ZeroLengthError:
            print("\ttry to your name")
        except SpaceNameError:
            print("\tdont enter space for name----try again")

