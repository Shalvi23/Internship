from flask import Flask,request
from database import execute_query,execute_select_query
server = Flask(__name__)
@server.get('/')
def homepage():
    return "Smart Agriculture IOT application"

@server.post('/add')
def add_data():
    sensor_id = request.form.get('sensor_id')
    moisture_level = request.form.get('moisture_level')
    query = f"insert into soil_moisture(sensor_id,moisture_level) values ('{sensor_id}','{moisture_level}')"
    execute_query(query)
    return f"data added with id {sensor_id} successfully"

@server.get('/get')
def display_data():
    query = f"select * from soil_moisture;"
    data = execute_select_query(query)
    return f"sensor_data: {data}"

@server.put('/update')
def update_data():
    sensor_id = request.form.get('sensor_id')
    moisture_level = request.form.get('moisture_level')
    query = f"UPDATE soil_moisture SET moisture_level = {moisture_level} WHERE sensor_id = '{sensor_id}'"
    execute_query(query)
    return f"Sensor {sensor_id} updated successfully"

@server.delete('/delete')
def delete_data():
    sensor_id = request.form.get('sensor_id')
    query = f"DELETE FROM soil_moisture WHERE sensor_id = '{sensor_id}'"
    execute_query(query)
    return f"Sensor {sensor_id} deleted successfully"

@server.get('/threshold')
def threshold_data():
    tre_moisture_level=request.form.get('tre_moisture_level')
    query = f"select * from soil_moisture where moisture_level <= {tre_moisture_level};"
    data= execute_select_query(query)
    return f"below threshold level = {data}"


if __name__ =='__main__':
    server.run(host='0.0.0.0',port=4000,debug=True)

