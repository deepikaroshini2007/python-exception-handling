class InvalidoptionError(Exception):
    pass
class quiz:
    def __init__(self):
        self.questions=["1.Who discovered gravity?\nA.Einstein\nB.Newton\nC.Galileo",
                        "2.Which is search engine?\nA.Google\nB.Chrome\nC.Windows",
                        "3.Who is known as the Missile Man of India?\nA.Mahatma Gandhi\nB.A.P.J.Abdul Kalam\nC.Nehru",
                        "4.How many champers in human heart?\nA.2\nB.4\nC.3",
                        "5.Importance of cybersecurity?\nA.Games\nB.Dataprotection\nC.Speed",
                        "6.Which planet is known as a Morning Star?\nA.Mars\nB.Jupiter\nC.venus",
                        "7.Which is the largest IT Company in india?\nA.TCS\nB.Infosys\n.C.Wipro",
                        "8.Which is the storage device?\nA.CPU\nB.RAM\nC.Harddisk"]
        self.answers=['B','A','B','B','B','C','A','C']
        self.score=0
    def startquiz(self):
        for i in range (len(self.questions)):
            while True:
                try:
                    print(self.questions[i])
                    ans=input("Enter option(A/B/C):").upper()
                    if ans not in ["A","B","C"]:
                        raise InvalidoptionError
                    break
                except InvalidoptionError:
                    print("Invalid option! Please enter (A/B/C)\n")
            if ans==self.answers[i]:
                print("Correct!")
                self.score+=1
            else:
                print("Wrong! ")
                print("Correct answer is :",self.answers[i])
    def display(self):
        print("Final Score:",self.score,"/",len(self.questions))
        if self.score<=3:
            print("Grade:Needs Improvement")
        elif self.score<=6:
            print("Grade:Good")
        else:
            print("Grade:Excellent")
q=quiz()
q.startquiz()
q.display()

