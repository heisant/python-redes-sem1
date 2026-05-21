"""
Lab 1.1: Información de Dispositivo de Red
Autor: [Tu nombre]
Fecha: 2026-05-20
Curso: Programación en Python I
"""

# Variables del dispositivo
device_name = "Router-Central-01"
device_type = "Cisco ISR 4321"
ip_address = "192.168.10.1"
subnet_mask = "255.255.255.0"
mac_address = "00:1A:2B:3C:4D:5E"
is_active = True
uptime_days = 45
num_interfaces = 4

# Cálculos
network_address = "192.168.10.0"
broadcast_address = "192.168.10.255"

# Salida formateada
print("=" * 50)
print("INFORMACIÓN DEL DISPOSITIVO DE RED")
print("=" * 50)
print(f"Nombre:        {device_name}")
print(f"Tipo:          {device_type}")
print(f"Dirección IP:  {ip_address}")
print(f"Máscara:       {subnet_mask}")
print(f"MAC:           {mac_address}")
print(f"Estado:        {'Activo' if is_active else 'Inactivo'}")
print(f"Uptime:        {uptime_days} días")
print(f"Interfaces:    {num_interfaces}")
print(f"Red:           {network_address}")
print(f"Broadcast:     {broadcast_address}")
print("=" * 50)

# Manipulación de MAC
mac_octets = mac_address.split(":")
print(f"\nOctetos MAC: {mac_octets}")
print(f"Primer octeto (OUI): {mac_octets[0]}:{mac_octets[1]}:{mac_octets[2]}")