import requests
import pandas as pd

APPLICATION_ID = "57d7b07fd850e3284438a81527abef51"

def APIusage(search_type, player_name_or_id ="N/A"):
    if search_type == "ID":
        url = "https://api.worldofwarships.com/wows/account/list/"
        params = {"application_id": APPLICATION_ID, "search": player_name_or_id, "limit": 1}
        response = requests.get(url, params=params).json()
        return response["data"][0]["account_id"]
    elif search_type == "AccountInfo":
        url = "https://api.worldofwarships.com/wows/account/info/"
        params = {"application_id": APPLICATION_ID, "account_id": player_name_or_id, "limit": 1}
        response = requests.get(url, params=params).json()
        return response
    elif search_type == "ShipInfo":
        url = "https://api.worldofwarships.com/wows/encyclopedia/ships/"
        params = {"application_id": APPLICATION_ID}
        response = requests.get(url, params = params).json()
        return response
    return None
def WRfind(player_stats):
    wr = float(player_stats["pvp"]["wins"]) / battles(player_stats)
    return wr
def battles(player_stats):
    return player_stats["pvp"]["battles"]
def playerStats(ign):
    player_stats = APIusage("AccountInfo",APIusage("ID", "DogeLoafBoi"))
    filtered_player_stats = player_stats["data"][str(APIusage("ID", "DogeLoafBoi"))]["statistics"]
    return filtered_player_stats
def allShips():
    ships = APIusage("ShipInfo")["data"]
    idsAndNames = {}
    for key,value in ships.items():
        idsAndNames[value["name"].lower()] = key
    return idsAndNames
def shipStats(ship_name, ids_and_names):
    statistics = APIusage("ShipInfo")["data"][ids_and_names[ship_name]]
    return statistics
wompWomp = shipStats("volunteer state", allShips())
df = pd.json_normalize(wompWomp)
df = pd.DataFrame(df).astype(str)
print(df)
