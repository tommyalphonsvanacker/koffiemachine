MENU = {
    "espresso": {
        "ingredients" : {
            "water": 50,
            "coffee": 18
    }, "cost": 1.5},
    "latte": {
        "ingredients" : {
            "water": 200,
            "milk": 150,
            "coffee": 24
        }, "cost": 2.5
    },
    "cappucino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24
        }, "cost": 3.0
    }
}
RESOURCES = {"water": 400, "milk": 500, "coffee": 200}

def is_resource_sufficient(order_ingredients) -> bool:
    for item in order_ingredients:
        if RESOURCES[item] >= order_ingredients[item] :
            return True
    return False

def print_fiche():
    print('Following resources available')
    print('-------------------')
    print(f'Water: {RESOURCES["water"]} ml.')
    print(f'Milk: {RESOURCES["milk"]} ml.')
    print(f'Coffee: {RESOURCES["coffee"]} g.')
    print('-------------------')

#TODO 1: ask user for drink

machine_working = True

while machine_working:
    choice = input('What would you like to drink(espresso/latte/cappucino):').lower()
    if choice == 'off':
        machine_working = False
#TODO 2: print report for machine owner
    elif choice == 'report':
        print_fiche()
    else:
        #TODO 3: check sufficient resources available
        drink = MENU[choice]
        if is_resource_sufficient(drink["ingredients"]):
            #TODO 4: process coins
            print('resource sufficient')



