'''channging values using key names
changing using update() method
adding new items using key names
adding new items using update() method'''
car = {'brand': 'audi', 'module':'q7'}
car['module'] = 's5'
print(car)
car['brand'] = 'rambo' 
print(car)
car.update({'module':'56'})
print(car)
car['color'] = 'black'
print(car)
car.update({'color': 'black'})
print(car)