import smbus2
import bme280
from pyzabbix import ZabbixMetric, ZabbixSender

# --- CONFIGURATION ---
ZABBIX_SERVER = 'X.X.X.X'
HOST_NAME = 'Nom_Hote_Zabbix'
I2C_ADDRESS = 0x76

# --- LECTURE CAPTEUR ---
bus = smbus2.SMBus(1)
calibration_params = bme280.load_calibration_params(bus, I2C_ADDRESS)
data = bme280.sample(bus, I2C_ADDRESS, calibration_params)

# --- PRÉPARATION DES DONNÉES ---
packet = [
    ZabbixMetric(HOST_NAME, 'bme280.temp', round(data.temperature, 2)),
    ZabbixMetric(HOST_NAME, 'bme280.humidity', round(data.humidity, 2)),
    ZabbixMetric(HOST_NAME, 'bme280.pressure', round(data.pressure, 2)),
]

# --- ENVOI ---
try:
    result = ZabbixSender(ZABBIX_SERVER).send(packet)
    print(f"Succès : {result}")
except Exception as e:
    print(f"Erreur lors de l'envoi : {e}")