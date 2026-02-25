'''
PASSWORD THINGS
password = 'admin'
old_password = input('please enter admin password')
if old_password == password:
    new_password = input('please input new password')
    password = new_password
    print('password successfully created')
else:
    print('wrong password')
'''
'''
QUIZ PROJECT
score = 0
print('q1 ; is antanctica cold or not')
ans1 = input()
if ans1 == 'cold':
    score += 1
else:
    print('incorrect') 
print('q2 ; what is the capital of Uganda')
ans2 = input()
if ans2 == 'kampala':
    score += 1
else:
    print('incorect')

print('q3 : who is the king of the jungle')
ans3 = input()
if ans3 == 'lion':
    score += 1
else:
    print('incorect') 

print(f'your total score is {score}')     
'''

 