''''
SETS
utensils ={'fork','spoon','knife'}
dishes = {'bowl','plate','cup'}
utensils.add('water') #adds water
#utensils.remove('fork') #removes fork
#utensils.clear() #removes everything
utensils.update(dishes) #combines the components of dishes and utensils
dinner_table = utensils.union(dishes)#does the same thing as update
print(utensils.difference(dishes))#this returns what is in utensils and not in dishes
for x in utensils: #prints a list of forks
   print(x)
   '''

#TURPLES
cars = ('audi','mercedes','lambo')  
print(cars)