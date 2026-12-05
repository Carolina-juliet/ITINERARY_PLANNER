import pandas as pd
def suggestion(destination):
    data=pd.read_csv("data/transport.csv")
    suggest=data[data["to_location"].str.lower()==destination.lower()].copy()
    suggest=suggest.dropna(subset="to_location")
    if suggest.empty:
        print("no transport suggestions provided")
        return
    for _, data1 in suggest.iterrows():
        print("From: ", data1["from_location"])
        print("To: ", data1["to_location"])
        print("Transport mode: ", data1["transport_mode"])
    return
if __name__=="__main__":
    destination="ooty"
    suggestion(destination)