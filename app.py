import pandas as pd
from influxdb_client import InfluxDBClient
from flask import Flask,render_template,request
from dotenv import load_dotenv
from datetime import datetime
import os

load_dotenv() 

#fetching data from .env
url = os.getenv("url")      
token = os.getenv("token")
org = os.getenv("org")
bucket = os.getenv("bucket")

#connection
client = InfluxDBClient(url=url, token=token, org=org)
query_api = client.query_api()

app=Flask(__name__)
@app.route("/",methods=["GET"])
def welcome():
    return "<h1> welcome to my-api</h1>"

@app.route("/form", methods=["GET", "POST"])    
def form():
    if request.method == "GET":
        return render_template('form.html')
    else:
        start_date = datetime.fromisoformat(request.form.get("start_date"))
        stop_date = datetime.fromisoformat(request.form.get("stop_date"))

        start_date = start_date.strftime("%Y-%m-%dT%H:%M:%SZ")
        stop_date = stop_date.strftime("%Y-%m-%dT%H:%M:%SZ")

        query = f'''from(bucket: "{bucket}")
        |> range(start: time(v: "{start_date}"), stop: time(v: "{stop_date}"))
        |> filter(fn: (r) => r._measurement == "weather")
        '''
    result = query_api.query_data_frame(org=org, query=query)
    if isinstance(result, list):
        result = result[0]
    if result.empty:
        return "<h2>No records found for the given date range.</h2>"
        
    return result.to_html(classes="table table-striped", index=False)


if __name__=="__main__":
    app.run(debug=True)
