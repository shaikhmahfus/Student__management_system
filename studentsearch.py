#studentsearch.py<--------file name and module name
import pickle
from idlelib.colorizer import prog_group_name_to_tag


def searchrecord():
    try:
        with open("NIT.data","rb") as fp:
            records=[]
            while(True):
                try:
                    record=pickle.load(fp)
                    records.append(record)
                except EOFError:
                    break
            #get student number from kbd to get other details from file
            try:
                sno=int(input("enter student number to get other details:"))
                found=False
                for record in records:
                    if(sno==record[0]):
                        found=True
                        break
                if(found):
                    print("\tstudent number:{}".format(record[0]))
                    print("\tstudent name:{}".format(record[1]))
                    print("\tstudent marks:{}".format(record[2]))
                else:
                    print("student record does not exist")
            except ValueError:
                print("\tdont enter alnums,strs and symbols for sno-----try again")
    except FileNotFoundError:
        print("file does not exist")



