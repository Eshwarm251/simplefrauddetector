Simple Fraud Detector
Made by Eshwar Mitran Shankar

Introduction

Banks often have fraud detection systems, where they evaluate transactions based on a variety of risk factors for fraud. I have put together a simple project that demonstrates simplistically how banks take action on transactions based on the level of risk each transaction has.

Admittedly, this programme uses basic Python, as this is currently my level of Python knowledge. Rather than replicating a legitimate fraud detector—which involves advanced programming and even machine learning—this programme serves to demonstrate knowledge of some basic concepts of fraud detection (e.g., risk factors, balancing convenience and security) and beginner competency in Python.

How It Works

The code works as follows:

1. Sample transactions
There is a sample of transactions in the list `merchant_list`. This transaction history is AI-generated and provides a mix of transactions with various levels of risk, from regular grocery shopping during the day to a large transaction on luxury watches at night.

2. Simulating a user
The function `generate_user` simulates a random user using 10 transactions from `merchant_list`. Ten transactions are chosen to provide adequate opportunity to show the risk evaluation system for different types of transactions.

3. Risk factors
The programme then prints the user profile to show the randomly drawn transactions. The transactions are classified as riskier based on 3 factors:
- Transaction took place between 12 am and 6 am (hours when most people are usually asleep and common businesses are closed).
- Transaction category is classified as a risky category.
- Transaction amount is large—over $1,000 (this far exceeds regular daily spending, so more caution is needed).

4. Risk point weights
Each risk factor is given a certain number of points to show its level of risk:
- Risky category: 30 points. This is the riskiest, as fraudsters often target categories where items are extremely easy to purchase and liquidate, so extra caution is needed.
- 12 am to 6 am: 25 points. This is risky because fraudsters often execute transactions in the wee hours so the cardholder is less likely to notice right away. However, some people genuinely make purchases at those hours (such as shift workers or late-night travellers), so it carries slightly less weight to avoid unnecessary hassle.
- Amount over $1,000: 20 points. Big-ticket transactions are always risky, but they do happen legitimately every now and then, so this factor carries the least weight and mainly becomes an issue when combined with other factors.

5. Actions and thresholds
The total number of points is computed for each transaction. The points are allocated so that a routine transaction goes through hassle-free, a slightly riskier transaction triggers two-factor authentication (2FA), and a high-risk transaction is blocked so the customer has to contact the bank for verification. This balances convenience with security:
- Below 30 points: No action required.
- Between 30 and 50 points: Require 2FA.
- More than 50 points: Block the transaction and require contacting the bank for further verification.
