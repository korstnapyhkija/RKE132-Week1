#Programm, mis kusib kasutajalt nime ja tervitab teda

#Algus
#Kusi kasutajalt eesnimi
#salvesta vaartus muutujasse first_name
#valjstab tervituse "Hello, <eesnimi>!"
#lopp

#first_name = input("Enter your first name:")
#print("Hello, " + first_name + "!")

#f_string
#print(f"Hello, {first_name}!")

#iseseisev ulesanne, programm kusib ja valjastab ka perekonnanime
first_name = input("Enter your first name:")
last_name = input("Enter your last name:")

print(f"Hello, {first_name} {last_name}!")
