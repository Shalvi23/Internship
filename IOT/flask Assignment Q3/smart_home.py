from flask import Flask,request
from database import execute_query,execute_select_query
server = Flask(__name__)
@server.get('/')
def homepage():
    return "<html><body><h>Smart_Home IOT application</h></body></html>"


@server.post('/add')
def add_data():
    light_status = request.form.get('light_status')
    fan_status = request.form.get('fan_status')
    temp = request.form.get('temp')
    query = f"insert into sensor_data(light_status,fan_status,temp) values ('{light_status}','{fan_status}','{temp}');" 
    execute_query(query)
    return f"Data added successfully!!"

@server.post('/get')
def display_data():
    query = f"select * from sensor_data"
    data = execute_select_query(query)
    return f"Data = {data}"

@server.get('/status')
def status():
    query = "SELECT * FROM sensor_data ORDER BY id DESC LIMIT 1"
    data = execute_select_query(query)
    if not data:
        return "No sensor data available"
    data = data[0]
    light = "ON" if int(data['light_status']) == 1 else "OFF"
    fan = "ON" if int(data['fan_status']) == 1 else "OFF"
    temp = data['temp']
    return f"""
    <html>
    <body>
        <h2>Smart Home Monitoring System</h2>
        <h3>Light Status: {light}</h3>
        <h3>Fan Status: {fan}</h3>
        <h3>Current Temperature: {temp} °C</h3>
    </body>
    </html>
    """

if __name__ =='__main__':
    server.run(host='0.0.0.0',port=6000,debug=True)

