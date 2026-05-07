# BME280 to Zabbix Monitoring

Ce projet permet de transformer un **Raspberry Pi 5** en une sonde environnementale intelligente. Il récupère les données de température, d'humidité et de pression atmosphérique d'un capteur **BME280** et les envoie automatiquement vers un serveur de monitoring **Zabbix**.

## 🚀 Fonctionnalités
*   Lecture en temps réel des données du capteur BME280 via le bus I2C.
*   Envoi des données vers Zabbix via le protocole **Zabbix Sender** (plus performant que l'agent passif).
*   Structure prête pour une automatisation via `cron`.

---

## 🛠 Matériel et Branchement

### Composants
*   Raspberry Pi 5 (ou version antérieure)
*   Capteur Bosch BME280 (I2C)

### Câblage (Broches Physiques)
Le capteur est branché sur le bus I2C par défaut du Raspberry Pi :

| Capteur BME280 | Raspberry Pi (Pin Physique) | Fonction |
| :--- | :--- | :--- |
| **VCC** | Pin 1 | 3.3V |
| **SDA** | Pin 3 | I2C Data |
| **SCL** | Pin 5 | I2C Clock |
| **GND** | Pin 9 | Ground |

---

## 💻 Installation

### 1. Activer l'I2C sur le Raspberry Pi
Lancez la configuration du système :
```bash
sudo raspi-config
