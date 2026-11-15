
# # args
# # def add_num(*multipleinputs):
# #     print(multipleinputs)

# # add_num(1,2,"tree",4,5,6,7,8)    


# # # kwargs 
# # def funtion(**anyinputs):
# #     for key , value in anyinputs.items():
# #         print(f"{key} : {value}")


# # funtion(name = "aman" , name2 = "shauya ", rollnum = 234)

# # # Yeh ek bad practice hai. Isko samajhne mein dimaag ghoom jayega!
# # complex_lambda = lambda x: "Zero" if x == 0 else ("Positive Even" if x > 0 and x % 2 == 0 else ("Positive Odd" if x > 0 else "Negative"))

# # print(complex_lambda(4)) # Output: Positive Even


# # lambdafuntionname = lambda x,y : "yes true !" if x==y else"no false ! " 

# # print(lambdafuntionname(5,2))


# # class me:
# #     def __init__(self , aboutmem : str ):
# #         self.aboutme = aboutmem
    
# #     def printartist(self):
# #         # name ="shaurya"
# #         iam="artist"
# #         print(f"hello my name is {self.aboutme} and i am {iam}")

# #     def printstyle(self):
# #         looks="modern and stylish"
# #         print(f"{self.aboutme} is ver {looks}")

# # callobject = me("shaurya")
# # callobject.printartist()
# # callobject.printstyle()


# # # list compershension 

# # matrix = [[f"({row},{column})" for row in range(1,3+1)] for column in range(1,5+1)]
# # for pritin2d in matrix:
# #     print(*pritin2d)



# #                                                                  OOPS                        .   
# # CLASSES 
# # normal class
# class car:
#     def __init__(self , brand , name):
#         self.__brand = brand
#         self.name= name
#     def Petrolcar(self):
#         return f"car brand is { self.__brand} and name is {self.name}"
#     def fuel(self): #polymorphism 
#         return "this is petrol car "


# # EV car class inheritence 
# # inheritence 
# class Ev(car):
#     def __init__(self, brand, name, price):
#         self.price = price
#         super().__init__(brand, name) # use for , cal lthe already created proeprties 
#     def fuel(self):#polymorphism 
#         return "this is Electric car "



# # object
# petrolcars = car("BMW" , "M5")
# evcars=Ev("BMW" , "i8" , 20000000)

# print(petrolcars.fuel())
# print(evcars.fuel())
        
# # encapsulation - packing a whole bock of code for no acces to other classes PRIVATE GETTER SETTER 



from collections import defaultdict

# Yeh humein diye gaye kachche raste (edges) hain
raste = [[5, 4], [4, 3],[0, 1], [0, 2], [3, 5], [5, 4], [4, 3]]



mapofgraph = defaultdict(list) 

for u , v in raste:
    mapofgraph[v].append(u)
    mapofgraph[u].append(v)

visitednode = set()

def helperfuntion(currentnode):
    print ("curent node is ", currentnode)
    visitednode.add(currentnode)

    for neighbour in mapofgraph[currentnode]:
        if neighbour not in visitednode:
            helperfuntion(neighbour)
        

print("helper funcntion started")
helperfuntion(3) #start from 0 or any source in quesiotn 