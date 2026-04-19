# -*- coding: utf-8 -*-
"""
Created on Thu Apr 16 21:42:27 2026

@author: Micha
"""


class dog:
    name = ''
    breed = ''
    age = 0
    weight = 0

dogs = {}

d1 = dog()
d1.key = 'Cookie'
d1.name = 'Cookie'
d1.breed = 'Border Collie'
d1.age = 4
d1.weight = 45
dogs[d1.key] = d1

d2 = dog()
d2.key = 'Patches'
d2.name = 'Patches'
d2.breed = 'French Brittany Spaniel'
d2.age = 9
d2.weight = 50
dogs[d2.key] = d2

d3 = dog()
d3.key = 'PeanutButter'
d3.name = 'PeanutButter'
d3.breed = 'Yellow Lab'
d3.age = 6
d3.weight = 39
dogs[d3.key] = d3


#Add dog

ans = input('select action: \n1: Add dog \n2: View dogs \n3: Find dog \n4: Quit \n\n')

while True: 
    
    if ans == '1':
        print('\n-Add dog? (yes or no)- \n')
        ans1 = input('')
        if ans1 in ('ok', 'okay', 'yes', 'sure', 'y'):
            key = input('Name of dog to be added: ')
        
            d = dog()
            d.key = key
            d.name = key
            d.breed = input('Enter dog breed: ')
            d.age = input('Enter dog age: ')
            d.weight = input('Enter dog weight (in Lb): ')
    
            dogs[key] = d
            ans = input('\nselect action: \n1: Add dog \n2: View dogs \n3: Find dog \n4: Quit \n\n')
        else:
            ans = input('\nselect action: \n1: Add dog \n2: View dogs \n3: Find dog \n4: Quit \n\n')
            
            
#View Dogs

    elif ans == '2':
        print('\n-View dogs-\n')
        for key, d in dogs.items():
            print(f'{key}- Breed: {d.breed} \nAge: {d.age} \nWeight: {d.weight}Lb\n')
        ans = input('\nselect action: \n1: Add dog \n2: View dogs \n3: Find dog \n4: Quit \n\n')

#Find dog
    
    elif ans == '3':
        print('\n-Find dog-\n')
        search = input('Enter name of dog to view: ')
        if search in dogs:
            d = dogs[search]
            print(f'\n{d.key}: {d.breed} \n{d.age} yr old \n{d.weight} Lb')
            ans = input('\nselect action: \n1: Add dog \n2: View dogs \n3: Find dog \n4: Quit \n\n')
        else:
            print('\nno dog by that name found.')
            ans = '1'
            

    elif ans == '4':
        print('\nThanks for browsing, have a "Pawesome" day!')
        break

    else: 
        print('\ninvalid action.')
        ans = input('\nselect action: \n1: Add dog \n2: View dogs \n3: Find dog \n4: Quit \n\n')
        
#quit