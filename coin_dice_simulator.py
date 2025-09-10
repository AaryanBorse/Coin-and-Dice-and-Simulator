import random

def flip_coin(n):
    results = []
    for _ in range(n):
        flip = random.choice(['H' , 'T'])
        results.append(flip)
    return results

############################################################

def roll_die(n_rolls , n_dice=1):
    results = []
    for _ in range(n_rolls):
        total = 0
        for _ in range(n_dice):
            total += random.randint(1,6)
        results.append(total)
    return results

############################################################

if __name__ == "__main__":

    flips = flip_coin(10)
    print("flip_coin: ",flips)

    rolls = roll_die(10, n_dice=1)
    print("Roll_die: ", rolls)

    rolls2 = roll_die(10 , n_dice=2)
    print("Roll Die: ", rolls2)

