# # def doubke(x):
# #     return x*2
# double = lambda x: x*2
# print(double(3))
# cubic = lambda x: x*x*x
# print(cubic(4))
# avg = lambda x,y:(x+y)/2
# print(avg(4,5))
# // Master dataset of items in checkout carts
# VARIABLE raw_prices_usd = [10.00, 45.50, 100.00, 250.00]

# // MAP takes a data list and transforms every item using an inline transformation rule
# VARIABLE final_prices_euros = MAP_TOOL(
#     raw_prices_usd, 
#     rule = LAMBDA(price): RETURN (price * 1.10) * 0.92
# )

# // The system executes that specific formula line across every item in the dataset automatically
# raw_pricess_usd=[10.00,45.40,100.00,250.00]
# rule=list(map(lambda x:(x*1.10)*0.92,raw_pricess_usd))
# print(rule)
# // Dataset: [Username, Score]
# VARIABLE leaderboard = [
#     ["SniperAce", 500],
#     ["ShadowNinja", 750],
#     ["PixelKnight", 500],
#     ["AlphaOmega", 900]
# ]

# // Intermediate sorting allows passing multiple priority rules as a combined tuple
# SORT_TOOL(
#     leaderboard, 
#     key = LAMBDA(player): RETURN (-player[1], player[0]) 
#     // The negative sign (-) inverts the numbers to sort the score from highest to lowest!
# )# key=list(map(lambda x: (x[0], x[1]),leaderboard))
# print(key)

# // Result order will be: AlphaOmega (900), ShadowNinja (750), PixelKnight (500), SniperAce (500)
leaderboard=[["Sniperace",500],["shadownijia",750],["pixelknight",500],["alphaomega",900]]

key =sorted(leaderboard,key=lambda s:(s[0],s[1]),reverse=True)
print(key)
