""" Simple programme that shows in a very simplified way how banking fraud detection works"""
import random
# Variety of possible transactions that will be randomly selected to generate a sample user profile.
merchant_list = [                                                                                                  
    {"merchantname": "Luxury_Watches_Direct", "category": "High-Value Jewelry", "hour": 6, "amount": 4890.00},
    {"merchantname": "Offshore_VIP_Casino", "category": "Online Gambling", "hour": 2, "amount": 3200.00},
    {"merchantname": "Crypto_Exchange_X", "category": "Cryptocurrency", "hour": 2, "amount": 450.00},
    {"merchantname": "Digital_GiftCards_247", "category": "Gift Cards", "hour": 1, "amount": 300.00},
    {"merchantname": "Global_Bet_Casino", "category": "Online Gambling", "hour": 13, "amount": 3100.50},
    {"merchantname": "Unknown_Overseas_Outlet", "category": "Cross-Border Retail", "hour": 11, "amount": 1850.75},
    {"merchantname": "Airline_Tickets_Direct", "category": "Travel", "hour": 3, "amount": 2150.00},
    {"merchantname": "Night_Electronics_Mart", "category": "Electronics", "hour": 4, "amount": 1350.00},
    {"merchantname": "GiftCard_Hub_SG", "category": "Gift Cards", "hour": 14, "amount": 250.00},
    {"merchantname": "NTUC FairPrice", "category": "Groceries", "hour": 1, "amount": 86.40},
    {"merchantname": "Apple_Store_SG", "category": "Electronics", "hour": 15, "amount": 1899.00},
    {"merchantname": "Kopitiam", "category": "Food & Beverage", "hour": 12, "amount": 6.80},
    {"merchantname": "Grab", "category": "Transport", "hour": 8, "amount": 18.50},
    {"merchantname": "SimplyGo", "category": "Public Transit", "hour": 9, "amount": 2.15},
    {"merchantname": "Popular Bookstore", "category": "Education & Books", "hour": 15, "amount": 42.90},
    {"merchantname": "Watsons", "category": "Pharmacy & Personal Care", "hour": 19, "amount": 34.60},
    {"merchantname": "Uniqlo", "category": "Apparel", "hour": 16, "amount": 119.80},
]
# Below function 'generate_user()' helps generate a random user with 10 random transactions from the above list.
def generate_user():
    global user
    user = random.sample(merchant_list,10)
start = input("Are you ready to start the fraud detector. Type 'y' for Yes and type 'n' for No.").lower().strip()
if start == 'y':
    fraud_detector = True
    while fraud_detector == True:
        generate_user()
        print("user profile:")
        for trans in user:
            print(trans)
        risky_categories = ["Cryptocurrency", "Gift Cards", "Online Gambling", "Cross-Border Retail", "High-Value Jewelry" ]
        print("\n" * 5)
        # Runs through each transaction and assigns points based on different risk factors in each transaction. 
        for trans in user:
            points = 0
            if trans["category"] in risky_categories:
                points += 30
            if 0 <=(trans["hour"]) <= 6:
                points += 25
            if trans["amount"] > 1000:
                points += 20
            print(trans)
            print(f"{points} points")
            # Depending on the total amount of points in each transaction, an appropriate action is suggested.
            if points < 30:
                print("no action required")
            elif 30 <= points <= 50:
                print("2FA Required")
            else:
                print('transaction blocked')
        restart = input("Do you want to restart the fraud detector. Type 'y' for Yes and type 'n' for No.").lower().strip()
        if restart == 'n':
            fraud_detector = False


