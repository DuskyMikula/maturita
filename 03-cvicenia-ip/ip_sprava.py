import requests

ROUTER_IP = "192.168.56.10"
USER = "admin"
PASSWORD = ""
TIMEOUT = 5

BASE_URL = f"http://{ROUTER_IP}/rest/ip/address"


def vypis_ip_adresy():
    try:
        response = requests.get(BASE_URL, auth=(USER, PASSWORD), timeout=TIMEOUT)
    except requests.RequestException as err:
        print(f"Chyba pripojenia: {err}")
        return []

    if response.status_code != 200:
        print(f"Chyba pri citani adries ({response.status_code}): {response.text}")
        return []

    addresses = response.json()
    for item in addresses:
        print(
            f"ID: {item.get('.id')} | "
            f"Adresa: {item.get('address')} | "
            f"Rozhranie: {item.get('interface')} | "
            f"Komentar: {item.get('comment', '')}"
        )
    return addresses


def pridaj_ip_adresu(adresa, rozhranie, komentar=""):
    payload = {
        "address": adresa,
        "interface": rozhranie,
        "comment": komentar,
    }
    try:
        response = requests.put(
            BASE_URL,
            auth=(USER, PASSWORD),
            json=payload,
            timeout=TIMEOUT,
        )
    except requests.RequestException as err:
        print(f"Chyba pripojenia: {err}")
        return None

    if response.status_code in (200, 201):
        vytvorena = response.json()
        print(f"IP adresa pridana. Nove ID: {vytvorena.get('.id')} ({vytvorena.get('address')})")
        return vytvorena

    print(f"Nepodarilo sa pridat IP adresu ({response.status_code}): {response.text}")
    return None


def uprav_ip_adresu(zaznam_id, nova_adresa=None, novy_komentar=None):
    payload = {}
    if nova_adresa:
        payload["address"] = nova_adresa
    if novy_komentar is not None:
        payload["comment"] = novy_komentar

    if not payload:
        print("Nebol zadany ziaden parameter na upravu.")
        return None

    url = f"{BASE_URL}/{zaznam_id}"
    try:
        response = requests.patch(
            url,
            auth=(USER, PASSWORD),
            json=payload,
            timeout=TIMEOUT,
        )
    except requests.RequestException as err:
        print(f"Chyba pripojenia: {err}")
        return None

    if response.status_code == 200:
        upravena = response.json()
        print(f"IP adresa {zaznam_id} upravena na: {upravena.get('address')}")
        return upravena

    print(f"Nepodarilo sa upravit IP adresu ({response.status_code}): {response.text}")
    return None


def vymaz_ip_adresu(zaznam_id):
    url = f"{BASE_URL}/{zaznam_id}"
    try:
        response = requests.delete(url, auth=(USER, PASSWORD), timeout=TIMEOUT)
    except requests.RequestException as err:
        print(f"Chyba pripojenia: {err}")
        return False

    if response.status_code in (200, 204):
        print(f"IP adresa {zaznam_id} bola odstranena.")
        return True

    print(f"Nepodarilo sa odstranit IP adresu ({response.status_code}): {response.text}")
    return False


def je_spravcovska_adresa(addresses, zaznam_id):
    for item in addresses:
        if item.get(".id") == zaznam_id:
            adresa = item.get("address", "")
            return adresa.startswith(f"{ROUTER_IP}/") or adresa == ROUTER_IP
    return False


def hlavne_menu():
    while True:
        print("\n--- Sprava IP adries (MikroTik REST API) ---")
        print("1 - Zobrazit aktualne IP adresy (GET)")
        print("2 - Pridat novu IP adresu (PUT)")
        print("3 - Upravit existujucu IP adresu (PATCH)")
        print("4 - Odstranit IP adresu (DELETE)")
        print("0 - Koniec")

        volba = input("Vyber moznost: ").strip()

        if volba == "1":
            vypis_ip_adresy()
        elif volba == "2":
            adresa = input("Nova IP adresa s maskou (napr. 10.10.20.1/24): ").strip()
            rozhranie = input("Rozhranie (napr. ether2): ").strip()
            komentar = input("Komentar (volitelne): ").strip()
            pridaj_ip_adresu(adresa, rozhranie, komentar)
        elif volba == "3":
            addresses = vypis_ip_adresy()
            zaznam_id = input("Zadaj .id zaznamu na upravu (napr. *2): ").strip()
            if je_spravcovska_adresa(addresses, zaznam_id):
                potvrdenie = input("Pozor, upravujes spravcovsku IP adresu. Pokracovat? (a/n): ").strip().lower()
                if potvrdenie != "a":
                    continue
            nova_adresa = input("Nova IP adresa s maskou (Enter = bez zmeny): ").strip()
            novy_komentar = input("Novy komentar (Enter = bez zmeny): ").strip()
            uprav_ip_adresu(
                zaznam_id,
                nova_adresa if nova_adresa else None,
                novy_komentar if novy_komentar else None,
            )
        elif volba == "4":
            addresses = vypis_ip_adresy()
            zaznam_id = input("Zadaj .id zaznamu na odstranenie (napr. *2): ").strip()
            if je_spravcovska_adresa(addresses, zaznam_id):
                print("Spravcovsku IP adresu pouzivanu pre REST API nemozno zmazat z tohto menu.")
                continue
            vymaz_ip_adresu(zaznam_id)
        elif volba == "0":
            break
        else:
            print("Neplatna volba.")


if __name__ == "__main__":
    hlavne_menu()
