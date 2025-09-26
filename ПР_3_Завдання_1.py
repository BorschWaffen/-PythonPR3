# Prysvoyuyemo zminniy dovilnyy ryadok
my_string = "Hello, World!"

# Pereviryayemo dovzhinu ryadka
if len(my_string) > 1:
    # Ves ryadok vid pershoho do peredostannoho u zvorotnomu poryadku
    result = my_string[-2::-1]  
    print(f"Vykhidnyy ryadok: {my_string}")
    print(f"Rezultat: {result}")
else:
    print("Ryadok zanadto korotkyy dlya vykonannya operatsiyi")