
# args
# def add_num(*multipleinputs):
#     print(multipleinputs)

# add_num(1,2,"tree",4,5,6,7,8)    


# # kwargs 
# def funtion(**anyinputs):
#     for key , value in anyinputs.items():
#         print(f"{key} : {value}")


# funtion(name = "aman" , name2 = "shauya ", rollnum = 234)

# # Yeh ek bad practice hai. Isko samajhne mein dimaag ghoom jayega!
# complex_lambda = lambda x: "Zero" if x == 0 else ("Positive Even" if x > 0 and x % 2 == 0 else ("Positive Odd" if x > 0 else "Negative"))

# print(complex_lambda(4)) # Output: Positive Even


# lambdafuntionname = lambda x,y : "yes true !" if x==y else"no false ! " 

# print(lambdafuntionname(5,2))


# class me:
#     def __init__(self , aboutmem : str ):
#         self.aboutme = aboutmem
    
#     def printartist(self):
#         # name ="shaurya"
#         iam="artist"
#         print(f"hello my name is {self.aboutme} and i am {iam}")

#     def printstyle(self):
#         looks="modern and stylish"
#         print(f"{self.aboutme} is ver {looks}")

# callobject = me("shaurya")
# callobject.printartist()
# callobject.printstyle()


# # list compershension 

# matrix = [[f"({row},{column})" for row in range(1,3+1)] for column in range(1,5+1)]
# for pritin2d in matrix:
#     print(*pritin2d)



#                                                                  OOPS                        .   

