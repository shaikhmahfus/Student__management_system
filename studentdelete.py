#studentdelete.py<--------file namenad module name
import pickle
def deleterecord():
    try:
        with open("NIT.data","rb") as rp:
            records=list()
            while(True):
                try:
                    record=pickle.load(rp)
                    records.append(record)
                except EOFError:
                    break
        #out-off 'with open() as indentation
        #for record in records
        #  print(record[0])
        #accept the student number and remove
        sno=int(input("enter student number to remove record"))
        found=False
        for record in records:
            if(record[0]==sno):
                found=True
                delrec=record
                break
        if(found):
            records.remove(delrec)
            print("student record deleted successfully")
            with open("NIT.data","wb") as wp:
                for record in records:
                    pickle.dump(record,wp)
        else:
            print("record does not exist")
    except FileNotFoundError:
        print("file does not exist")
