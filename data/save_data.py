import pandas as pd
import argparse
import os

def save_data(data: str, time: str) -> None:

    ping1, ping2, ping3, ping4, maximum = transform_data(data)
    
    if not os.path.exists("ping_data.csv"):
        df = pd.DataFrame(columns=["time", "ping1", "ping2", "ping3", "ping4", "max"])
    else:
        df = pd.read_csv("ping_data.csv")
    
    df = pd.concat([pd.DataFrame([[time, ping1, ping2, ping3, ping4, maximum]], columns=df.columns), df])
    # df.reset_index(drop=True, inplace=True)
    
    df.to_csv("ping_data.csv", index=False)

def transform_data(data: str) -> tuple[int, int, int, int, int]:

    res = []
    num_times = data.split("bytes=32 time")

    print(num_times)
    
    assert len(num_times) == 5, "Should ping 4 times but something is wrong!"

    for i in range(1, 5):
        time = num_times[i]
        str_time = time.split("ms ")[0]
        
        if str_time == "<1":
            res.append(0)
        else:
            res.append(int(str_time[1:]))
    
    # Add the maximum of all the pings
    res.append(max(res))

    print(f"res: {res}")
    return tuple(res)

if __name__=="__main__":
    
    parser = argparse.ArgumentParser()
    parser.add_argument("--ping_data", help="A string representation of the command output you get if you ping the router", type=str)
    parser.add_argument("--ping_time", help="The time the ping was made", type=str)

    args = parser.parse_args()

    print(f"args.ping_data: {args.ping_data}")
    print(f"args.ping_time: {args.ping_time}")

    if args.ping_data and args.ping_time:
        data = args.ping_data
        time = args.ping_time

        save_data(data, time)