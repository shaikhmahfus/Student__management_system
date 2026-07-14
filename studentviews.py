#studentviews.py<-------------file name and module name
import pickle
def getallrecords():
    try:
        with open("NIT.data","rb") as fp:
            print("="*50)
            print("\tstudent details")
            print("="*50)
            while(True):
                try:
                    record=pickle.load(fp)
                    for val in record:
                        print("\t{}".format(val),end="\t")
                    print()
                except EOFError:
                    print("*"*50)
                    break
    except FileNotFoundError:
        print("file does not exist")
def getrecord():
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
                print("dont enter alnums,strs and symbols for sno---try again")
    except FileNotFoundError:
        print("file does not exist")

