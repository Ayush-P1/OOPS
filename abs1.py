class library:
    def __init__(self,name):
        self.name =name 

s1=library("ayush")
print(s1.name)
del s1.name
print(s1.name)