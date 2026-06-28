


# starting variables
gold = 0
gems = 0
pick_lvl = 1
miners = 0
pres_lvl = 0
clicks = 0
pick_cost = 40
miner_cost = 1000

# define functions
def mine():
    global gold, clicks, pick_lvl
    gold = gold + pick_lvl
    clicks = clicks + 1

def buy_pick():
    global pick_lvl, gold, pick_cost
    if gold >= pick_cost:
        gold = gold - pick_cost
        pick_lvl = pick_lvl + 1
        pick_cost = round(pick_cost * 1.05)

def buy_miner():
    global gold, miners, miner_cost, miner_per_tick
    if gold >= miner_cost:
        gold = gold - miner_cost
        miners = miners + 1
        miner_cost = round(miner_cost * 1.05)
