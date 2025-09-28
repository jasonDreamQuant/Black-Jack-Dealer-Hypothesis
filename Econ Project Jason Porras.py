#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat May 10 18:14:17 2025

@author: jasonp
"""
import random
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind
import numpy as np



def blackjack_game():
    #there are 4 decks here
    deck = [2, 3, 4, 5, 6, 7, 8, 9, 10,
            'J', 'Q', 'K', 'A'] * 6
    random.shuffle(deck)
    
    #create empty lists for the player and the dealer
    playerHand = []
    dealerHand = []

    #dealing cards from the deck to the turn 
    def dealCard(turn):
        card = deck.pop()
        turn.append(card)

    #making a function for the hand
    def total(hand):
        total = 0
        aces = 0
        #adding values to each hand and total
        for card in hand:
            if card == 'J' or card == 'Q' or card == 'K':
                total += 10
            elif card == 'A':
                aces += 1
            elif card == 2 or card == 3 or card == 4 or card == 5 or card == 6 or card == 7 or card == 8 or card == 9 or card == 10:
                total += card

    #making aces be 1 or 11 
        for i in range(aces):
            if total + 11 <= 21:
                total += 11
            if total + 11 > 21:
                total += 1

        return total


#dealing 2 cards to both player and dealer at the start 
    for _ in range(2):
        dealCard(playerHand)
        dealCard(dealerHand)

#making player hit until 17 or above as common sense move 
    while total(playerHand) < 17:
        dealCard(playerHand)

    # dealer hits if under 17 or above too 
    while total(dealerHand) < 17:
        dealCard(dealerHand)

    # calculate  total
    player_total = total(playerHand)
    dealer_total = total(dealerHand)

    if player_total > 21: 
        return 'Dealer'
    if dealer_total > 21:
        return 'Player'
    if player_total > dealer_total:
        return 'Player'
    if dealer_total > player_total:
        return 'Dealer'
    return 'Tie'

#determine winner ^








#store the win counts for each run
player_counts = []
dealer_counts = []

#run multiple simulations
for _ in range(100):  # 100 simulations
    results = [blackjack_game() for _ in range(100)]  #100 games per sim
    df = pd.DataFrame(results, columns=['Winner'])

    player_total = (df['Winner'] == 'Player').sum()
    dealer_total = (df['Winner'] == 'Dealer').sum()

    player_counts.append(player_total)
    dealer_counts.append(dealer_total)

#convert to numpy arrays
player_counts = np.array(player_counts)
dealer_counts = np.array(dealer_counts)

#run two-tailed t-test
t_stat, p_value = ttest_ind(player_counts, dealer_counts)

print(f"T-statistic: {t_stat:.20f}")
print(f"P-value: {p_value:.20f}")

if p_value < 0.05:
    print("Reject the null hypothesis: There is a significant difference.")
else:
    print("Fail to reject the null hypothesis: No significant difference detected.")




player_wins = []
dealer_wins = []
ties = []

player_total = 0
dealer_total = 0
tie_total = 0

#count every win from player or dealer 

for winner in df['Winner']:
    if winner == 'Player':
        player_total += 1
    elif winner == 'Dealer':
        dealer_total += 1 
    elif winner == 'Tie':
        tie_total += 1
    
   
      #append the wins to the player/dealer total to graph after   
    player_wins.append(player_total)
    dealer_wins.append(dealer_total)
    ties.append(tie_total)
    
plt.plot(player_wins, label= 'player wins', color= 'black' )

plt.plot(dealer_wins, label= 'dealer wins', color = 'blue')


plt.xlabel('Amount of Games')

plt.ylabel('Total wins')

plt.legend()

plt.show()

print(f"Player Wins: {player_total}")
print(f"Dealer Wins: {dealer_total}")

print(f"Average Player Wins: {np.mean(player_wins):.2f}")
print(f"Average Dealer Wins: {np.mean(dealer_wins):.2f}")

#%%
plt.hist(player_counts, alpha=0.7, label='Player Wins')
plt.hist(dealer_counts, alpha=0.8, label='Dealer Wins')
plt.xlabel('Wins per 100 Games')
plt.ylabel('Frequency')
plt.legend()
plt.title('Distribution of Wins Across 100 Simulations')
plt.show()
#%%
print("Player win rate:", player_total / len(df))
print("Dealer win rate:", dealer_total / len(df))
print("Tie rate:", tie_total / len(df))



#%%


import numpy as np
import scipy as sp

def blackjack_ttest(results):
    # convert winner list to binary outcomes
    dealer_wins = np.array([1 if r == 'Dealer' else 0 for r in results])
    player_wins = np.array([1 if r == 'Player' else 0 for r in results])
    
    # Run two-sample t-test (equal variances assumed)
    ttest = sp.stats.ttest_ind(dealer_wins, player_wins)
    print(f"T-statistic: {ttest.statistic}, p-value (two-tailed): {ttest.pvalue}")
    
    # one-tailed adjustment: we're testing if dealer wins > player
    if ttest.statistic > 0:
        p_value_one_tailed = ttest.pvalue / 2
    else:
        p_value_one_tailed = 1 - (ttest.pvalue / 2)
    
    print(f"One-tailed p-value: {p_value_one_tailed}")

    if p_value_one_tailed > 0.05:
        return "Do not reject the null hypothesis — no strong evidence that the dealer wins more."
    else:
        return "Reject the null hypothesis — dealer may win more often."

results = [blackjack_game() for _ in range(200)]
print(blackjack_ttest(results))