from flask import Flask, request, jsonify
import requests
import mysql.connector
# import csv
from mysql.connector import Error
import pandas as pd

app = Flask(__name__)

db_config = {
    'host': '127.0.0.1',
    'port': 3306,
    'user': 'root',  
    'password': '098769543210',
    'database': 'Ranger_motion'
}


from flask import Flask
app = Flask(__name__)

# @app.route('/')
# def home():
#     return 'Hello from MacBook!'

# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=5000)  # ← important!


@app.route('/students', methods=['GET'])
def get_students():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()
        return jsonify(rows)
    except mysql.connector.Error as err:
        return jsonify({'error': str(err)}), 500
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()



@app.route('/students', methods=['POST'])
def post_students():
    data = request.get_json()
    rollno = data.get('rollno')
    name = data.get('name')
    marks = data.get('marks')
    grade = data.get('grade')
    city = data.get('city')

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO students (rollno, name, marks, grade, city) VALUES (%s , %s, %s, %s, %s)", (rollno ,name, marks, grade, city))
        conn.commit()
        return jsonify({'message': 'Student added successfully'}), 201
    except mysql.connector.Error as err:
        return jsonify({'error': str(err)}), 500
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


@app.route('/students/<int:rollno>', methods=['PUT'])
def update_students(rollno):
    data = request.get_json()
    name = data.get('name')
    marks = data.get('marks')
    grade = data.get('grade')
    city = data.get('city')

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE students SET name = %s, marks = %s, grade = %s, city = %s WHERE rollno = %s",(name, marks, grade, city, rollno))
        conn.commit()
        cursor.close()
        conn.close()

        if cursor.rowcount == 0:
            return jsonify({'message': 'No Student found with that rollno'}), 404

        return jsonify({'message': 'Student updated successfully'}), 200

    except mysql.connector.Error as err:
        return jsonify({'error': str(err)}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()   



@app.route('/students/<int:rollno>', methods=['DELETE'])
def delete_student(rollno):
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM students WHERE rollno = %s", (rollno,))
        conn.commit()

        if cursor.rowcount == 0:
            return jsonify({'message': 'No student found with that rollno'}), 404

        cursor.close()
        conn.close()
        return jsonify({'message': 'Student deleted successfully'}), 200

    except mysql.connector.Error as err:
        return jsonify({'error': str(err)}), 500


@app.route('/insert_data', methods=['GET'])
def insert_data():
    response = requests.get('https://jsonplaceholder.typicode.com/users').json()
    # data = response.json()

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()

        # x = []

        # for i in data:
        #     x.append((i.get('id'),i.get('name'),i.get('username'),i.get('email'),i.get('phone')))

        x = [(i.get('id'),i.get('name'),i.get('username'),i.get('email'),i.get('phone'))for i in response]

        #     # user_id = i.get('id')
            # name = i.get('name')
            # username = i.get('username')
            # email = i.get('email')
            # phone = i.get('phone')

        cursor.executemany("INSERT INTO data (id, name, username, email, phone) VALUES (%s, %s, %s, %s, %s)",x)
            # (user_id, name, username, email, phone)

        conn.commit()
        return jsonify({'message': 'Data inserted successfully'}), 200

    except mysql.connector.Error as err:
        return jsonify({'error': str(err)}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

@app.route('/post_data', methods=['POST'])
def post_data():
    data = request.get_json()
    id = data.get('id')
    name = data.get('name')
    username = data.get('username')
    email = data.get('email')
    phone = data.get('phone')

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO data (id, name, username, email, phone) VALUES (%s , %s, %s, %s, %s)", (id ,name, username, email, phone))
        conn.commit()
        return jsonify({'message': 'data added successfully'}), 201
    except mysql.connector.Error as err:
        return jsonify({'error': str(err)}), 500
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

@app.route('/put_data/<int:id>', methods=['PUT'])
def update_data(id):
    data = request.get_json()
    name = data.get('name')
    username = data.get('username')
    email = data.get('email')
    phone = data.get('phone')

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE data SET name = %s, username = %s, email = %s, phone = %s WHERE id = %s",(name, username, email, phone, id))
        conn.commit()
        cursor.close()
        conn.close()

        if cursor.rowcount == 0:
            return jsonify({'message': 'No Student found with that rollno'}), 404

        return jsonify({'message': 'Student updated successfully'}), 200

    except mysql.connector.Error as err:
        return jsonify({'error': str(err)}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()   

@app.route('/delete_data/<int:id>', methods=['DELETE'])
def delete_data(id):
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM data WHERE id = %s", (id,))
        conn.commit()

        if cursor.rowcount == 0:
            return jsonify({'message': 'No data found with that id'}), 404

        cursor.close()
        conn.close()
        return jsonify({'message': 'data deleted successfully'}), 200

    except mysql.connector.Error as err:
        return jsonify({'error': str(err)}), 500



def run_url(url):
    response = requests.get(url)
    return response.json()


@app.route('/combine_data', methods=['GET'])
def insert_combine_data():
    posts = run_url('https://jsonplaceholder.typicode.com/posts')

    albums = run_url('https://jsonplaceholder.typicode.com/albums')

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()

        # x = [(i.get('userId'),i.get('id'),i.get('body'))for i in posts]

        # cursor.executemany("INSERT INTO combine_data (userId, id, body) VALUES (%s, %s, %s)",x)

        # y = [(j.get('id'),j.get('title'))for j in albums]

        # cursor.executemany("UPDATE combine_data SET title = %s WHERE id = %s ",y)

        z = [(i.get('userId'),i.get('id'),i.get('body'),j.get('title'))for i, j in zip(posts, albums)]

        cursor.executemany(
            "INSERT INTO combine_data (userId, id, body, title) VALUES (%s, %s, %s, %s)",z)


        conn.commit()
        return jsonify({'message': 'Data inserted successfully'}), 200

    except mysql.connector.Error as err:
        return jsonify({'error': str(err)}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()









@app.route('/upload_media', methods=['POST'])
def upload_media():

    try:
        
        file = request.files["file"]


        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()

        required_columns = ['id', 'name', 'email', 'age']

        df = pd.read_csv(file)

        uploaded_columns = list(df.columns)

        if uploaded_columns != required_columns:
            return ({"error": "Invalid csv columns",
                     "expedted columns": required_columns,
                     "recieved columns": uploaded_columns}), 500

        data = df.to_dict(orient='records')
        print(data)

        x = [(i.get('id'),i.get('name'),i.get('email'),i.get('age'))for i in data]

        cursor.executemany("INSERT INTO user_data (id, name, email, age) VALUES (%s, %s, %s, %s)",x)

        conn.commit()
        return jsonify({'message': 'CSV data inserted successfully'}), 200
    
    except mysql.connector.Error as err:
        return jsonify({'error': str(err)}), 500
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()



if __name__ == '__main__':
    app.run(debug=True)

# if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=5050)  # ← important!

