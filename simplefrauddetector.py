""" Simple programme that shows in a very simplified way how banking fraud detection woRks"""
import random
# Variety of possible transactions that will be randomly selected to generate a sample user profile.
merchant_list = [                                                                                                  
    {"merchant name": "Luxury_Watches_Direct", "category": "High-Value Jewelry", "hour": 6, "amount": 4890.00},
    {"merchant name": "Offshore_VIP_Casino", "category": "Online Gambling", "hour": 2, "amount": 3200.00},
    {"merchant name": "Crypto_Exchange_X", "category": "Cryptocurrency", "hour": 2, "amount": 450.00},
    {"merchant name": "Digital_GiftCards_247", "category": "Gift Cards", "hour": 1, "amount": 300.00},
    {"merchant name": "Global_Bet_Casino", "category": "Online Gambling", "hour": 13, "amount": 3100.50},
    {"merchant name": "Unknown_Overseas_Outlet", "category": "Cross-Border Retail", "hour": 11, "amount": 1850.75},
    {"merchant name": "Airline_Tickets_Direct", "category": "Travel", "hour": 3, "amount": 2150.00},
    {"merchant name": "Night_Electronics_Mart", "category": "Electronics", "hour": 4, "amount": 1350.00},
    {"merchant name": "GiftCard_Hub_SG", "category": "Gift Cards", "hour": 14, "amount": 250.00},
    {"merchant name": "NTUC FairPrice", "category": "Groceries", "hour": 1, "amount": 86.40},
    {"merchant name": "Apple_Store_SG", "category": "Electronics", "hour": 15, "amount": 1899.00},
    {"merchant name": "Kopitiam", "category": "Food & Beverage", "hour": 12, "amount": 6.80},
    {"merchant name": "Grab", "category": "Transport", "hour": 8, "amount": 18.50},
    {"merchant name": "SimplyGo", "category": "Public Transit", "hour": 9, "amount": 2.15},
    {"merchant name": "Popular Bookstore", "category": "Education & Books", "hour": 15, "amount": 42.90},
    {"merchant name": "Watsons", "category": "Pharmacy & Personal Care", "hour": 19, "amount": 34.60},
    {"merchant name": "Uniqlo", "category": "Apparel", "hour": 16, "amount": 119.80},
]
# Below function 'generate_user()' helps generate a random user with 10 random transactions from the above list.
def generate_user():
    global user
    user = random.sample(merchant_list,10)
start = input("Are you ready to start the fraud detector. Type 'y' for Yes and type 'n' for No.").lower().strip()
if start == 'y':
    fraud_detector = True
    while fraud_detector == True:
        print("\n")
        generate_user()
        print("user profile:")
        for trans in user:
            print(trans)
        risky_categories = ["Cryptocurrency", "Gift Cards", "Online Gambling", "Cross-Border Retail", "High-Value Jewelry" ]
        print("\n" * 5)
        # Runs through each transaction and assigns points based on different risk factors in each transaction. 
        for trans in user:
            points = 0
            print(trans)
            if trans["category"] in risky_categories:
                points += 30
                print("Category of Transaction in Risky Category.")
            if 0 <=(trans["hour"]) <= 6:
                points += 25
                print("Transaction took place in Odd Hours between 12am and 6am.")
            if trans["amount"] > 1000:
                points += 20
                print("Transaction amount is a large amount of over $1000.")
            print(f"total points: {points} points")
            # Depending on the total amount of points in each transaction, an appropriate action is suggested.
            if points < 30:
                print("Action required : no action required.")
            elif 30 <= points <= 50:
                print("Action required : 2FA Required.")
            else:
                print("Action required : transaction blocked. Contact the bank for verification")
            print("\n")
        restart = input("Do you want to restart the fraud detector. Type 'y' for Yes and type 'n' for No.").lower().strip()
        if restart != 'y':
            fraud_detector = False
