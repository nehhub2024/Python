from random import randint

class Train:
    def __init__(slf,trainno):
        slf.trainno = trainno
        
    def book(self,fro, to):
        print(f"Ticket is booked in tain no:{self.trainno} from {fro} to {to}")
        
    def getstatus(self):
        print(f"Train no:{self.trainno} is running on")
    def getFare(self,fro,to):
        print(f"Ticket fair in train no: {self.trainno} from {fro} to {to} is {randint(222,5555)}")        

t=Train(8852)
t.book("DDU","BBSR")
t.getstatus()
t.getFare("BBSR","DDU")            