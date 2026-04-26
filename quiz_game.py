class InvalidoptionError(Exception):
pass
class quiz:
def __init__(self):
self.questions=[&quot;1.Who discovered gravity?\nA.Einstein\nB.Newton\nC.Galileo&quot;,
&quot;2.Which is search engine?\nA.Google\nB.Chrome\nC.Windows&quot;,
&quot;3.Who is known as the Missile Man of India?\nA.Mahatma Gandhi\nB.A.P.J.Abdul
Kalam\nC.Nehru&quot;,
&quot;4.How many champers in human heart?\nA.2\nB.4\nC.3&quot;,
&quot;5.Importance of cybersecurity?\nA.Games\nB.Dataprotection\nC.Speed&quot;,
&quot;6.Which planet is known as a Morning Star?\nA.Mars\nB.Jupiter\nC.venus&quot;,
&quot;7.Which is the largest IT Company in india?\nA.TCS\nB.Infosys\n.C.Wipro&quot;,
&quot;8.Which is the storage device?\nA.CPU\nB.RAM\nC.Harddisk&quot;]
self.answers=[&#39;B&#39;,&#39;A&#39;,&#39;B&#39;,&#39;B&#39;,&#39;B&#39;,&#39;C&#39;,&#39;A&#39;,&#39;C&#39;]
self.score=0
def startquiz(self):
for i in range (len(self.questions)):
while True:
try:
print(self.questions[i])
ans=input(&quot;Enter option(A/B/C):&quot;).upper()
if ans not in [&quot;A&quot;,&quot;B&quot;,&quot;C&quot;]:
raise InvalidoptionError
break

except InvalidoptionError:
print(&quot;Invalid option! Please enter (A/B/C)\n&quot;)
if ans==self.answers[i]:
print(&quot;Correct!&quot;)
self.score+=1
else:
print(&quot;Wrong! &quot;)
print(&quot;Correct answer is :&quot;,self.answers[i])
def display(self):
print(&quot;Final Score:&quot;,self.score,&quot;/&quot;,len(self.questions))
if self.score&lt;=3:
print(&quot;Grade:Needs Improvement&quot;)
elif self.score&lt;=6:
print(&quot;Grade:Good&quot;)
else:
print(&quot;Grade:Excellent&quot;)
q=quiz()
q.startquiz()
q.display()
