from netmiko import ConnectHandler
from getpass import getpass
import yaml

username = input("Username: ")
password = getpass("Password: ")

with open("inventory/devices.yaml") as file:
    inventory = yaml.safe_load(file)

vlan_config = [
    "vlan 10",
    "name IT",
    "vlan 20",
    "name HR",
    "vlan 30",
    "name SALES",
]

for switch in inventory["switches"]:

    print("=" * 60)
    print(f"Connecting to {switch['name']} ({switch['ip']})")

    device = {
        "device_type": switch["device_type"],
        "host": switch["ip"],
        "username": username,
        "password": password,
    }

    try:
        connection = ConnectHandler(**device)

        print("Connected")

        output = connection.send_config_set(vlan_config)

        print(output)

        connection.save_config()

        print(f"Configuration saved on {switch['name']}")

        connection.disconnect()

    except Exception as e:
        print(f"Failed on {switch['name']}")
        print(e)
