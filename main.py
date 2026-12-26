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
RESOURCES = {"water": 600, "milk": 500, "coffee": 400}

total = 0
profit = 0

def make_coffee(drink_name, drink_ingredients, drink_cost):
    global profit
    for item in drink_ingredients:
        RESOURCES[item] -= drink_ingredients[item]
    
    profit += float(drink_cost)
    print(f'Here is your {drink_name}')



def is_payment_sufficient(user_payment: float, drink_cost: float) -> bool:
    """ returns True if payment is sufficient else False"""
    if user_payment >= drink_cost:
        refund_value = round(user_payment - drink_cost,2)
        print(f'Here is your refund: ${refund_value}')
        return True
    else:
        print("not enough coins inserted.")
        return False


def process_coins() -> float:
    "returns total amount of coins inserted"
    global total
    total = int(input('How many quarters inserted: ')) * 0.25
    total += int(input('How many dimes inserted: ')) * 0.1
    total += int(input('How many nickles inserted: ')) * 0.05
    total += int(input('How many pennies inserted: ')) * 0.01
    return round(total, 2)

def is_resource_sufficient(order_ingredients) -> bool:
    """returns True if resource sufficient else, False"""
    for item in order_ingredients:
        if RESOURCES[item] >= order_ingredients[item] :
            return True
        else:
            print(f'Sorry. insufficient {item} available.')
            return False

def print_fiche():
    print('Following resources available')
    print('-------------------')
    print(f'Water: {RESOURCES["water"]} ml.')
    print(f'Milk: {RESOURCES["milk"]} ml.')
    print(f'Coffee: {RESOURCES["coffee"]} g.')
    print(f'Money: ${profit}')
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
            payment = process_coins()
            if is_payment_sufficient(payment, drink["cost"]):
                #TODO 5: make coffee
                make_coffee(choice, drink["ingredients"], drink["cost"])



