from config import DHCP_CONFIG


def _zabezpec_ip_na_rozhrani(client, interface, interface_address):
    ok, addresses, error = client.get("ip/address")
    if not ok:
        print(f"[CHYBA] Nepodarilo sa nacitat IP adresy: {error}")
        return False

    for item in addresses:
        if item.get("interface") == interface:
            print(f"[INFO] Rozhranie {interface} uz ma IP adresu: {item.get('address')}")
            return True

    payload = {
        "address": interface_address,
        "interface": interface,
        "comment": "LAN pre DHCP server",
    }
    ok, data, error = client.put("ip/address", payload)
    if not ok:
        print(f"[CHYBA] Pridanie IP adresy na {interface} zlyhalo: {error}")
        return False

    print(f"[OK] Pridana IP adresa {data.get('address')} na rozhranie {interface}")
    return True


def _vytvor_ip_pool(client, pool_name, pool_ranges):
    ok, pools, error = client.get("ip/pool")
    if not ok:
        print(f"[CHYBA] Nepodarilo sa nacitat IP pooly: {error}")
        return False

    for item in pools:
        if item.get("name") == pool_name:
            print(f"[INFO] IP pool '{pool_name}' uz existuje ({item.get('ranges')}).")
            return True

    payload = {
        "name": pool_name,
        "ranges": pool_ranges,
    }
    ok, data, error = client.put("ip/pool", payload)
    if not ok:
        print(f"[CHYBA] Vytvorenie IP poolu zlyhalo: {error}")
        return False

    print(f"[OK] Vytvoreny IP pool '{data.get('name')}' s rozsahom {data.get('ranges')}")
    return True


def _vytvor_dhcp_siet(client, network_address, gateway, dns_server):
    ok, networks, error = client.get("ip/dhcp-server/network")
    if not ok:
        print(f"[CHYBA] Nepodarilo sa nacitat DHCP siete: {error}")
        return False

    for item in networks:
        if item.get("address") == network_address:
            print(f"[INFO] DHCP siet {network_address} uz existuje.")
            return True

    payload = {
        "address": network_address,
        "gateway": gateway,
        "dns-server": dns_server,
    }
    ok, data, error = client.put("ip/dhcp-server/network", payload)
    if not ok:
        print(f"[CHYBA] Vytvorenie DHCP siete zlyhalo: {error}")
        return False

    print(f"[OK] Vytvorena DHCP siet {data.get('address')} (brana {data.get('gateway')})")
    return True


def _vytvor_dhcp_server(client, server_name, interface, pool_name, lease_time):
    ok, servers, error = client.get("ip/dhcp-server")
    if not ok:
        print(f"[CHYBA] Nepodarilo sa nacitat DHCP servery: {error}")
        return False

    for item in servers:
        if item.get("name") == server_name:
            print(f"[INFO] DHCP server '{server_name}' uz existuje na rozhrani {item.get('interface')}.")
            return True

    payload = {
        "name": server_name,
        "interface": interface,
        "address-pool": pool_name,
        "lease-time": lease_time,
        "disabled": "false",
    }
    ok, data, error = client.put("ip/dhcp-server", payload)
    if not ok:
        print(f"[CHYBA] Vytvorenie DHCP servera zlyhalo: {error}")
        return False

    print(f"[OK] Vytvoreny a aktivovany DHCP server '{data.get('name')}' na {data.get('interface')}")
    return True


def nakonfiguruj_dhcp(client, cfg=DHCP_CONFIG):
    print("\n=== Konfiguracia DHCP servera ===")
    if not _zabezpec_ip_na_rozhrani(client, cfg["interface"], cfg["interface_address"]):
        return False
    if not _vytvor_ip_pool(client, cfg["pool_name"], cfg["pool_ranges"]):
        return False
    if not _vytvor_dhcp_siet(client, cfg["network_address"], cfg["gateway"], cfg["dns_server"]):
        return False
    if not _vytvor_dhcp_server(
        client,
        cfg["server_name"],
        cfg["interface"],
        cfg["pool_name"],
        cfg["lease_time"],
    ):
        return False
    print("[HOTOVO] Konfiguracia DHCP servera prebehla uspesne.")
    return True


def zobraz_stav_dhcp(client):
    print("\n--- Aktualny stav DHCP ---")
    ok_p, pools, err_p = client.get("ip/pool")
    ok_n, networks, err_n = client.get("ip/dhcp-server/network")
    ok_s, servers, err_s = client.get("ip/dhcp-server")

    if not (ok_p and ok_n and ok_s):
        print(f"[CHYBA] Nepodarilo sa nacitat stav DHCP: {err_p or err_n or err_s}")
        return

    print("IP Pooly:")
    for item in pools:
        print(f"  - {item.get('name')}: {item.get('ranges')}")

    print("DHCP Siete:")
    for item in networks:
        print(f"  - {item.get('address')} | brana: {item.get('gateway')} | DNS: {item.get('dns-server', '-')}")

    print("DHCP Servery:")
    for item in servers:
        print(
            f"  - {item.get('name')} | rozhranie: {item.get('interface')} | "
            f"pool: {item.get('address-pool')} | disabled: {item.get('disabled')}"
        )
