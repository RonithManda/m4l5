list1=[1,2,3,4,5]
list2=[6,7,8,9,10]
sum=map(lambda x,y:x+y,list1,list2)
print(list(sum))

list3=[10,20,30,40,50]
def cube(x):
    return x**3
cubelist=list(map(cube,list3))
print(cubelist)