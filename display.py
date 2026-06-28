# imports
import tkinter as tk
from tkinter import ttk
import game

# build ui
def build_ui(frame):

    # refresh display
    def refresh():
        gold_label.config(text = "Gold: " + str(game.gold))
        gems_label.config(text = "Gems: " + str(game.gems))
        pick_lvl_label.config(text = "Pickaxe Level: " + str(game.pick_lvl) + " (Next Level: " + str(game.pick_cost) + " gold)")
        miners_label.config(text = "Miners: " + str(game.miners))
        pres_lvl_label.config(text = "Prestige: " + str(game.pres_lvl))

        frame.after(100, refresh)


    # adding labels
    gold_label = tk.Label(frame, text = "Gold: " + str(game.gold))
    gems_label = tk.Label(frame, text = "Gems: " + str(game.gems))
    pick_lvl_label = tk.Label(frame, text = "Pickaxe Level: " + str(game.pick_lvl) + " (Next Level: " + str(game.pick_cost) + " gold)")
    miners_label = tk.Label(frame, text = "Miners: " + str(game.miners))
    pres_lvl_label = tk.Label(frame, text = "Prestige: " + str(game.pres_lvl))

    # placing labels
    gold_label.grid(column = 0, row = 0, sticky = tk.W)
    gems_label.grid(column = 0, row = 1, sticky = tk.W)
    pick_lvl_label.grid(column = 0, row = 2, sticky = tk.W)
    miners_label.grid(column = 0, row = 3, sticky = tk.W)
    pres_lvl_label.grid(column = 0, row = 4, sticky = tk.W)


    # adding buttons
    pick_lvl_btn = tk.Button(frame, text = "Buy Pickaxe Level", command = game.buy_pick)
    mine_btn = tk.Button(frame, text = "MINE", command = game.mine)
    buy_miner_btn = tk.Button(frame, text = "Buy Miner", command = game.buy_miner)

    # placing buttons
    pick_lvl_btn.grid(column = 0, row = 5)
    mine_btn.grid(column = 1, row = 5)
    buy_miner_btn.grid(column = 2, row = 5)

    refresh()
