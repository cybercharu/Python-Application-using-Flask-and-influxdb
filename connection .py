import pandas as pd
df = pd.read_csv("updated_file.csv")
if "Unnamed: 0" in df.columns:
    df = df.drop(columns=["Unnamed: 0"])

df["Formatted Date"] = pd.to_datetime(df["Formatted Date"], errors="coerce", utc=True)
df["Formatted Date"] = df["Formatted Date"].dt.strftime('%Y-%m-%dT%H:%M:%SZ')
df.insert(0, "measurement", "weather")

with open("weather_fixed.csv", "w") as f:
    f.write("#datatype measurement,dateTime:RFC3339,tag,tag,double,double\n")
    f.write("#group false,false,false,false,false,false\n")
    f.write("#default weather,,,,,\n")
    df.to_csv(f, index=False)