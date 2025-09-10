#client_vm1.py
import socket
import time
import random
from sensor_data_pb2 import SensorReading

HOST = '1.2.3.4' # replace with actual IP address of server
PORT = 65432 # port to listen on (non privileged ports are < 1023)

def send_sensor_data():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect((HOST, PORT))
            print(f"Connected to {HOST}:{PORT}")

            while True:
                # Create SensorReading message
                sensor_reading = SensorReading()
                sensor_reading.temperature = round(random.uniform(20.0, 30.0), 2)
                sensor_reading.humidity = round(random.uniform(40.0, 60.0), 2)
                sensor_reading.timestampo = int(time.time() * 1000) # milliseconds
                sensor_reading.sensor_id = "sensor_A123"

                #Serialize the message to bytes
                serialized_data = sensor_reading.SerializeToString()
                print(f"Sending: Temperature = {sensor_reading.temperature}, Humiditiy = {sensor_reading.humidity}, Timestamp = {sensor_reading.timestamp}, Sensor_ID = {sensor_reading.sensor_id}")

                # Send the length of the message first (Important for reliable reading)
                # Using a fixed-size header for the message length
                message_length = len(serialized_data)
                s.sendall(message_length.to_bytes(4, 'big')) # 4 bytes for length

                # send the actual serialized data
                s.sendall(serialized_data)
                time.sleep(2) # send every 2 seconds

        except ConnectionRefusedError:
            print(f"Connected refused. Make sure VM2 server is running on {HOST}:{PORT} and is reachable")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    send_sensor_data()
