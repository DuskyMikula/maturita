from config import SNMP_CONFIG


def _nastav_snmp_community(client, community_name, allowed_addresses):
    ok, communities, error = client.get("snmp/community")
    if not ok:
        print(f"[CHYBA] Nepodarilo sa nacitat SNMP community: {error}")
        return False

    existujuca_id = None
    for item in communities:
        if item.get("name") == community_name:
            existujuca_id = item.get(".id")
            break

    payload = {
        "name": community_name,
        "addresses": allowed_addresses,
        "read-access": "true",
        "write-access": "false",
        "security": "none",
    }

    if existujuca_id:
        ok, data, error = client.patch(f"snmp/community/{existujuca_id}", payload)
        if not ok:
            print(f"[CHYBA] Aktualizacia SNMP community '{community_name}' zlyhala: {error}")
            return False
        print(f"[OK] Aktualizovane SNMP community '{data.get('name')}' pre rozsah {data.get('addresses')}")
        return True

    ok, data, error = client.put("snmp/community", payload)
    if not ok:
        print(f"[CHYBA] Vytvorenie SNMP community '{community_name}' zlyhalo: {error}")
        return False

    print(f"[OK] Vytvorene SNMP community '{data.get('name')}' (read-only, rozsah {data.get('addresses')})")
    return True


def _aktivuj_snmp_sluzbu(client, contact, location, trap_community, trap_version):
    payload = {
        "enabled": "true",
        "contact": contact,
        "location": location,
        "trap-community": trap_community,
        "trap-version": str(trap_version),
    }
    ok, _, error = client.post("snmp/set", payload)
    if not ok:
        print(f"[CHYBA] Aktivacia globalnej sluzby SNMP zlyhala: {error}")
        return False

    print(f"[OK] Sluzba SNMP aktivovana (kontakt: {contact}, lokalita: {location})")
    return True


def nakonfiguruj_snmp(client, cfg=SNMP_CONFIG):
    print("\n=== Konfiguracia SNMP servera ===")
    if not _nastav_snmp_community(client, cfg["community_name"], cfg["allowed_addresses"]):
        return False
    if not _aktivuj_snmp_sluzbu(
        client,
        cfg["contact"],
        cfg["location"],
        cfg["community_name"],
        cfg["trap_version"],
    ):
        return False
    print("[HOTOVO] Konfiguracia SNMP servera prebehla uspesne.")
    return True


def zobraz_stav_snmp(client):
    print("\n--- Aktualny stav SNMP ---")
    ok_s, settings, err_s = client.get("snmp")
    ok_c, communities, err_c = client.get("snmp/community")

    if not (ok_s and ok_c):
        print(f"[CHYBA] Nepodarilo sa nacitat stav SNMP: {err_s or err_c}")
        return

    print(
        f"Globalne nastavenie: enabled={settings.get('enabled')} | "
        f"contact={settings.get('contact', '')} | "
        f"location={settings.get('location', '')} | "
        f"trap-community={settings.get('trap-community', '')}"
    )
    print("Community profily:")
    for item in communities:
        print(
            f"  - {item.get('name')} | adresy: {item.get('addresses')} | "
            f"read: {item.get('read-access')} | write: {item.get('write-access')}"
        )
