import serial
from prometheus_client import start_http_server, Gauge

# Connect to Arduino
ser = serial.Serial('/dev/ttyACM0', 9600, timeout=1)

# Establish Signal Variables
sensor_value = Gauge('arduino_sensor_value', 'Photodiode reading')
arduino_time = Gauge('arduino_time_ms', 'Arduino millis')

# Start Prometheus HTTP endpoint
start_http_server(8000)

while True:
    line = ser.readline().decode().strip()
    if not line:
        continue

    try:
        t, val = line.split(',')
        arduino_time.set(float(t))
        sensor_value.set(float(val))
    except ValueError:
        pass
    
    