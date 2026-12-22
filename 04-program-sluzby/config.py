ROUTER_URL = "http://192.168.56.10"
ROUTER_USER = "admin"
ROUTER_PASSWORD = ""
VERIFY_SSL = False
TIMEOUT = 5

DHCP_CONFIG = {
    "interface": "ether2",
    "interface_address": "10.10.30.1/24",
    "pool_name": "dhcp_pool_lan",
    "pool_ranges": "10.10.30.100-10.10.30.200",
    "network_address": "10.10.30.0/24",
    "gateway": "10.10.30.1",
    "dns_server": "8.8.8.8,1.1.1.1",
    "server_name": "dhcp_lan",
    "lease_time": "1h",
}

SYSLOG_CONFIG = {
    "action_name": "syslogServer",
    "remote_ip": "192.168.56.1",
    "remote_port": "514",
    "log_format": "syslog",
    "topics": ["info", "warning", "error"],
    "prefix": "CHR-LAB",
}

SNMP_CONFIG = {
    "community_name": "skola-ro",
    "allowed_addresses": "192.168.56.0/24",
    "contact": "admin@ss-nizna.sk",
    "location": "Ucebna IMT - CHR Lab",
    "trap_version": "2",
}
