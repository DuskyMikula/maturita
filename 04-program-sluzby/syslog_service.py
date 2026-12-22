from config import SYSLOG_CONFIG


def _nastav_syslog_akciu(client, action_name, remote_ip, remote_port, log_format):
    ok, actions, error = client.get("system/logging/action")
    if not ok:
        print(f"[CHYBA] Nepodarilo sa nacitat logovacie akcie: {error}")
        return False

    existujuca_id = None
    for item in actions:
        if item.get("name") == action_name:
            existujuca_id = item.get(".id")
            break

    if existujuca_id:
        payload = {
            "remote": remote_ip,
            "remote-port": str(remote_port),
            "remote-log-format": log_format,
        }
        ok, data, error = client.patch(f"system/logging/action/{existujuca_id}", payload)
        if not ok:
            print(f"[CHYBA] Aktualizacia Syslog akcie '{action_name}' zlyhala: {error}")
            return False
        print(f"[OK] Aktualizovana Syslog akcia '{action_name}' -> {data.get('remote')}:{data.get('remote-port')}")
        return True

    payload = {
        "name": action_name,
        "target": "remote",
        "remote": remote_ip,
        "remote-port": str(remote_port),
        "remote-log-format": log_format,
    }
    ok, data, error = client.put("system/logging/action", payload)
    if not ok:
        print(f"[CHYBA] Vytvorenie Syslog akcie '{action_name}' zlyhalo: {error}")
        return False

    print(f"[OK] Vytvorena Syslog akcia '{data.get('name')}' -> {data.get('remote')}:{data.get('remote-port')}")
    return True


def _pridaj_logovacie_pravidla(client, action_name, topics, prefix):
    ok, rules, error = client.get("system/logging")
    if not ok:
        print(f"[CHYBA] Nepodarilo sa nacitat pravidla logovania: {error}")
        return False

    existujuce = set()
    for item in rules:
        if item.get("action") == action_name:
            existujuce.add(item.get("topics", ""))

    for topic in topics:
        if topic in existujuce:
            print(f"[INFO] Pravidlo pre kategoriu '{topic}' -> '{action_name}' uz existuje.")
            continue

        payload = {
            "topics": topic,
            "action": action_name,
            "prefix": prefix,
        }
        ok, data, error = client.put("system/logging", payload)
        if not ok:
            print(f"[CHYBA] Pridanie pravidla pre '{topic}' zlyhalo: {error}")
            return False

        print(f"[OK] Pridane pravidlo: topics={data.get('topics')} -> action={data.get('action')}")

    return True


def nakonfiguruj_syslog(client, cfg=SYSLOG_CONFIG):
    print("\n=== Konfiguracia Syslog servera ===")
    if not _nastav_syslog_akciu(
        client,
        cfg["action_name"],
        cfg["remote_ip"],
        cfg["remote_port"],
        cfg["log_format"],
    ):
        return False
    if not _pridaj_logovacie_pravidla(
        client,
        cfg["action_name"],
        cfg["topics"],
        cfg["prefix"],
    ):
        return False
    print("[HOTOVO] Konfiguracia Syslog servera prebehla uspesne.")
    return True


def zobraz_stav_syslog(client):
    print("\n--- Aktualny stav Syslog ---")
    ok_a, actions, err_a = client.get("system/logging/action")
    ok_r, rules, err_r = client.get("system/logging")

    if not (ok_a and ok_r):
        print(f"[CHYBA] Nepodarilo sa nacitat stav Syslog: {err_a or err_r}")
        return

    print("Vzdialene logovacie akcie:")
    for item in actions:
        if item.get("target") == "remote":
            print(
                f"  - {item.get('name')} | server: {item.get('remote')}:{item.get('remote-port')} | "
                f"format: {item.get('remote-log-format', 'default')}"
            )

    print("Pravidla logovania:")
    for item in rules:
        print(f"  - topics: {item.get('topics')} -> action: {item.get('action')} (prefix: {item.get('prefix', '')})")
