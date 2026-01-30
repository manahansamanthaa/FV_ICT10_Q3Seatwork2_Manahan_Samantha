from pyscript import display 

a = float(input('Enter grade level:'))
b = str(input('Enter section:'))

if a >= 7 and b == "Emerald":
    print('Green hornets')

elif a >= 7 and b == "Ruby":
    print('Red bulldogs')

elif a >= 7 and b == "Sapphire":
    print('Blue bears')

elif a >= 7 and b == "Topaz": 
    print('Yellow Tigers')

else: 
    print('Aw sorry')