
import random


temp = {"2":2,
        "3":3,
        "4":4,
        "5":5,
        "6":6,
        "7":7,
        "8":8,
        "9":9,
        "10":10,
        "J":11,
        "Q":12,
        "K":13,
        "A":14,}
arr = ["H", "C", "D", "S"]

def create_card(rank:str, suite:str) -> dict:
    return {"rank": rank,
            "suite": suite,
            "value": temp[rank]}
# print(create_card("7", "H"))
    
def compare_cards(p1_card: dict, p2_card: dict) -> str:
    if p1_card["value"] > p2_card["value"]:
        return "p1"
    if p1_card["value"] < p2_card["value"]:
        return "p2"
    else:
        return "WAR"
    
def create_deck() -> list[dict]:
    result = []
    for i in arr:
        for j in temp:
            result.append(create_card(j, i))
    return result


def shuffle(deck: list[dict]) -> list[dict]:
    e = 0
    while e < 1000:
        index1 = random.randint(0, 51)
        index2 = random.randint(0, 51)
        if index1 == index2:
            continue
        deck[index1] , deck[index2] = deck[index2] , deck[index1]
        e += 1
    return deck

def create_player(name: str ="AI") -> dict:
    return {"name": name,
            "hand": [],
            "won_pile": []}

def init_game() -> dict:
    player1 = create_player("shay")
    player2 = create_player()
    decks = create_deck()
    shuffle_deck = shuffle(decks)
    player1["hand"].append(shuffle_deck[:26])
    player2["hand"].append(shuffle_deck[26:])
    
    return {"deck": shuffle_deck,
            "player1": player1,
            "player2": player2
            }
    
def play_round(player_1: dict, player_2: dict)-> None:
    


print(init_game())   

 
# decks = create_deck()
# print(shuffle(decks))       

