


import data

def show_rank():
    if data.score >= 4:
        print("Rank: Excellent")
    elif data.score >= 2:
        print("Rank: Good")
    else:
        print("Rank: Weak")