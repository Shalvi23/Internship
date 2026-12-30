from flask import Flask,request,jsonify

from database import execute_query, execute_select_query

srv = Flask(__name__)

@srv.get('/')
def homepage():
    return f"sensor_readings"

@srv.route('/sensor', methods=['GET', 'POST', 'PUT', 'DELETE'])
def sensor():
    if request.method=='GET':
        query = f"select * from sensor_data"
        readings = execute_select_query(query)
        extra_msg=f"readings = {readings}"

    elif request.method == 'POST':
        id = request.get_json().get('id')
        temp = request.get_json().get('temp')
        humidity = request.get_json().get('humidity')

        query = f"insert into sensor_data(id, temp, humidity) values('{id}', '{temp}', '{humidity}');"
        execute_query(query)
        extra_msg = "Readings is added into table !!!"

    elif request.method == 'PUT':
        extra_msg = "Reading is updated !!!"

    elif request.method == 'DELETE':
        id = request.get_json().get('id')
        query = f"delete from sensor_data where id = {id};"
        execute_query(query)
        extra_msg = "Readings for device are deleted !!!"

    custom_response = {
        "Response Code": 200,
        "Response msg": "OK",
        "extra msg": extra_msg
    }

    return jsonify(custom_response)

if __name__ == '__main__':
    srv.run(host='0.0.0.0', port=4000, debug=True)