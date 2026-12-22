# Dokumentácia REST API v nástroji Postman

Tento priečinok obsahuje exportovanú Postman kolekciu a premenné prostredia pre prácu s REST API rozhraním systému **MikroTik RouterOS v7 (CHR)**.

## Obsah priečinka

- `mikrotik_chr_rest_api.postman_collection.json` – kolekcia 23 zdokumentovaných HTTP požiadaviek rozdelených do 5 tematických priečinkov
- `mikrotik_chr_lab.postman_environment.json` – prostredie s premennými pre pripojenie k virtuálnemu smerovaču

## Postup importu do nástroja Postman

1. V aplikácii Postman klikneme na **Import** a vyberieme oba súbory `.json` z tohto priečinka.
2. V pravom hornom rohu vyberieme aktívne prostredie **MikroTik CHR – Lab**.
3. Otvoríme nastavenie prostredia a upravíme hodnoty podľa vlastnej inštalácie:
   - `base_url` – adresa smerovača (predvolene `http://192.168.56.10`, prípadne `https://192.168.56.10`)
   - `router_user` – prihlasovacie meno (`admin` alebo `apiuser`)
   - `router_password` – heslo používateľa v RouterOS
   - `address_id` – interné `.id` záznamu zistené z požiadavky `GET IP Addresses` (napr. `*2`)
   - `syslog_action_id` – interné `.id` vzdialenej Syslog akcie (napr. `*4`)
4. Autentifikácia **Basic Auth** je nastavená centrálne na úrovni celej kolekcie a jednotlivé požiadavky ju automaticky dedia.

## Štruktúra kolekcie

| Priečinok | Počet požiadaviek | Pokryté endpointy |
|---|---|---|
| `01 - System a rozhrania` | 2 | `GET /rest/system/resource`, `GET /rest/interface` |
| `02 - IP adresy` | 4 | `GET`, `PUT /rest/ip/address`, `PATCH`, `DELETE /rest/ip/address/{{address_id}}` |
| `03 - DHCP server` | 6 | `GET`, `PUT` na `/rest/ip/pool`, `/rest/ip/dhcp-server/network`, `/rest/ip/dhcp-server` |
| `04 - Syslog` | 7 | `GET`, `PUT`, `PATCH` na `/rest/system/logging/action`, `GET`, `PUT` na `/rest/system/logging` |
| `05 - SNMP` | 4 | `GET`, `PUT /rest/snmp/community`, `GET /rest/snmp`, `POST /rest/snmp/set` |

## Dôležité poznámky k RouterOS v7 REST API

- Pri požiadavkách s telom (`PUT`, `PATCH`, `POST`) musí byť nastavená hlavička `Content-Type: application/json`, inak RouterOS vráti chybu `415 Unsupported Media Type`.
- Interné identifikátory záznamov (`.id`) začínajú znakom `*` (napr. `*2`). Tento znak sa v URL nesmie percent-kódovať na `%2A`.
- Globálne konfiguračné menu bez zoznamu záznamov (napríklad `/rest/snmp`) nepodporuje `PATCH` – na zmenu parametrov sa používa `POST /rest/snmp/set`.

## Čo zostáva dokončiť (finálna verzia)

- [ ] Uložiť ukážkové reálne odpovede (Examples) priamo z bežiaceho MikroTik CHR do kolekcie
- [ ] Doplniť základné automatické testy v záložke Tests (kontrola stavových kódov 200/201/204)
- [ ] Pridať snímky obrazovky z Postmanu do písomnej dokumentácie
