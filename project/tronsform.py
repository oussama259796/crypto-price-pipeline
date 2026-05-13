from datetime import datetime


def tronsform(data):
    
    result = []
    for coin in data:
            result.append({
                "name": coin["name"],
                "price":coin["current_price"],
                "market_cap": coin["market_cap"],
                "volume": coin["total_volume"],
                "timestamp":datetime.now()   
            })
    return result
    
