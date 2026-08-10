
bids = {}
bidding_finished = False


def find_highest_bidder(bidding_record):
    if not bidding_record:
        print("No bids were placed.")
        return

    highest_bid = 0
    winner = ""
    for bidder in bidding_record:
        bid_amount = bidding_record[bidder]
        if winner == "" or bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    print(f"The winner is {winner} with a bid of ${highest_bid}.")


while not bidding_finished:
    name = input("What is your name? ").strip()
    if name == "":
        print("Name cannot be empty.")
        continue

    while True:
        bid_text = input("What is your bid? $").strip()
        if bid_text.isdigit():
            bid = int(bid_text)
            break
        print("Please enter a whole number, for example 100.")

    if name in bids and bids[name] >= bid:
        print(f"{name} has already bid ${bids[name]}, keeping the higher one.")
    else:
        bids[name] = bid

    while True:
        should_continue = input("Are there any other bidders? Type 'yes' or 'no': ").strip().lower()
        if should_continue in ["yes", "no"]:
            break
        print("Please type 'yes' or 'no'.")

    if should_continue == "no":
        find_highest_bidder(bids)
        bidding_finished = True
    else:
        # 盲拍：清掉屏幕上的历史出价，避免下一个人看到
        print("\n" * 20)
