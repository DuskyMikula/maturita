# Program na konfiguráciu služieb cez REST API

Tento priečinok obsahuje modulárny program v jazyku Python na automatizovanú konfiguráciu sieťových služieb na smerovači **MikroTik CHR (RouterOS v7)** prostredníctvom REST API:

- **DHCP server** (IP adresa na LAN rozhraní, IP Pool, DHCP Network, DHCP Server)
- **Syslog server** (vzdialená akcia `remote` na UDP port 514 a samostatné pravidlá pre kategórie `info`, `warning`, `error`)
- **SNMP server** (vytvorenie read-only community s obmedzením povolených IP adries a zapnutie globálneho SNMP agenta cez `POST /rest/snmp/set`)

## Štruktúra modulov

- `config.py` – pripojovacie údaje k smerovaču a konfiguračné parametre jednotlivých služieb
- `api_client.py` – trieda `MikroTikClient` nad `requests.Session()` na odosielanie HTTP požiadaviek a spracovanie chýb RouterOS
- `dhcp_service.py` – funkcie na konfiguráciu a kontrolu stavu DHCP servera
- `syslog_service.py` – funkcie na konfiguráciu a kontrolu stavu vzdialeného Syslog logovania
- `snmp_service.py` – funkcie na konfiguráciu a kontrolu stavu SNMP agenta a community profilu
- `main.py` – hlavné interaktívne konzolové menu programu
- `requirements.txt` – požadované externé Python knižnice (`requests`)

## Inštalácia a spustenie

1. Nainštalujeme knižnicu `requests`:

```bash
pip install -r requirements.txt
```

2. V súbore `config.py` upravíme `ROUTER_URL`, `ROUTER_USER` a `ROUTER_PASSWORD` podľa nášho virtuálneho smerovača MikroTik CHR.
3. Spustíme program:

```bash
python3 main.py
```

## Čo zostáva dokončiť (finálna verzia)

- [ ] Pridať do menu možnosť vrátenia/vymazania testovacej konfigurácie služieb (`DELETE`)
- [ ] Doplniť načítanie prihlasovacích údajov a parametrov z externého konfiguračného súboru / argumentov príkazového riadku
- [ ] Otestovať beh proti reálnemu MikroTik CHR cez HTTPS (`www-ssl` s CA certifikátom `rest-ca.crt`)
- [ ] Zdokumentovať reálne výstupy testovania (pridelená DHCP adresa, zachytený Syslog paket, výstup `snmpwalk`)
