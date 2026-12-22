import requests

ROUTER_IP = "192.168.56.10"
USER = "admin"
PASSWORD = ""
TIMEOUT = 5

url = f"http://{ROUTER_IP}/rest/ip/address"


def nacitaj_ip_adresy():
    try:
        response = requests.get(url, auth=(USER, PASSWORD), timeout=TIMEOUT)
    except requests.RequestException as err:
        print(f"Chyba pripojenia k smerovacu: {err}")
        return

    if response.status_code == 200:
        addresses = response.json()
        if not addresses:
            print("Na smerovaci nie su nastavene ziadne IP adresy.")
            return
        for item in addresses:
            print(
                f"ID: {item.get('.id')} | "
                f"Adresa: {item.get('address')} | "
                f"Rozhranie: {item.get('interface')} | "
                f"Komentar: {item.get('comment', '')}"
            )
    else:
        print(f"Chyba: {response.status_code}")
        print(response.text)


if __name__ == "__main__":
    nacitaj_ip_adresy()
