# MikroTik CHR – virtuálny stroj a aktivácia REST API

Tento priečinok obsahuje postup nasadenia virtuálneho smerovača **MikroTik Cloud Hosted Router (CHR)** s operačným systémom RouterOS v7 v prostredí **Oracle VM VirtualBox**, základné sieťové nastavenie a aktiváciu rozhrania REST API (HTTP aj HTTPS).

## Adresný plán laboratórnej siete

| Rozhranie | Režim adaptéra (VirtualBox) | IP adresa | Účel v učebnej pomôcke |
|---|---|---|---|
| `ether1` | Host-Only Adapter | `192.168.56.10/24` | Správa smerovača (REST API, WinBox, SSH), odosielanie Syslog správ a SNMP dopyty z hostiteľa (`192.168.56.1`) |
| `ether2` | Internal Network (`lab-lan`) | `10.10.20.1/24` (v cvičení 2 upravená na `10.10.30.1/24`) | Testovacia LAN sieť pre praktické cvičenia s IP adresami a DHCP server |

## 1. Stiahnutie obrazu a vytvorenie virtuálneho stroja

1. Zo stránky [mikrotik.com/download](https://mikrotik.com/download) stiahneme sekciu **Cloud Hosted Router** – stabilnú verziu RouterOS v7 vo formáte **VDI image** (pre VirtualBox; v prípade VMware sa použije formát VMDK).
2. Archív rozbalíme do pracovného priečinka virtuálnych strojov (napr. `chr-7.x.vdi`).
3. V programe Oracle VM VirtualBox vytvoríme nový virtuálny stroj (**New**):
   - **Name:** `MikroTik-CHR-Lab`
   - **Type:** `Linux`
   - **Version:** `Other Linux (64-bit)`
   - **Base Memory:** `256 MB`
   - **Processors:** `1 CPU`
   - **Hard disk:** *Use an Existing Virtual Hard Disk File* → vyberieme rozbalený súbor `.vdi`.

## 2. Nastavenie sieťových kariet

V nastaveniach virtuálneho stroja (**Settings → Network**) nakonfigurujeme dva sieťové adaptéry:

- **Adapter 1 (`ether1`):**
  - Enable Network Adapter: zaškrtnuté
  - Attached to: **Host-Only Adapter** (napr. `VirtualBox Host-Only Ethernet Adapter`, zvyčajne sieť `192.168.56.0/24`, kde hostiteľský počítač má adresu `192.168.56.1`)
- **Adapter 2 (`ether2`):**
  - Enable Network Adapter: zaškrtnuté
  - Attached to: **Internal Network**
  - Name: `lab-lan`

## 3. Prvé spustenie a aktivácia REST API (HTTP)

1. Spustíme virtuálny stroj a v konzole sa prihlásime predvoleným menom `admin` bez hesla (stlačením Enter).
2. RouterOS vyzve na zmenu hesla (pre laboratórne testy nastavíme vlastné heslo, prípadne si ho uložíme do Postman premenných a `config.py`).
3. Skontrolujeme rozhrania a priradíme statickú IP adresu na `ether1`:

```routeros
/interface print
/ip address add address=192.168.56.10/24 interface=ether1 comment="Management REST API"
/ip address print
```

4. Overíme a zapneme webovú službu `www` potrebnú pre REST API cez HTTP (port 80):

```routeros
/ip service print
/ip service enable www
```

5. Z hostiteľského počítača overíme dostupnosť smerovača a REST API:

```bash
ping 192.168.56.10
curl -u admin http://192.168.56.10/rest/system/resource
```

Ak smerovač vráti JSON objekt s informáciami o verzii RouterOS, vyťažení CPU a dostupnej pamäti, REST API funguje správne.

## 4. Šifrovaný prístup HTTPS (`www-ssl`) a vyhradený API používateľ

V reálnej prevádzke sa nepoužíva nešifrovaný HTTP prenos, pretože HTTP Basic Authentication posiela meno a heslo zakódované iba v Base64. Nasledujúce príkazy vygenerujú lokálnu certifikačnú autoritu, serverový certifikát pre IP adresu smerovača, aktivujú službu `www-ssl` (port 443) a vytvoria používateľa s obmedzenými právami iba pre REST API:

```routeros
/certificate/add name=rest-ca common-name=rest-ca key-usage=key-cert-sign,crl-sign days-valid=3650
/certificate/sign rest-ca
:delay 3s
/certificate/add name=rest-https common-name=192.168.56.10 subject-alt-name=IP:192.168.56.10 days-valid=365
/certificate/sign rest-https ca=rest-ca
:delay 3s
/certificate/export-certificate rest-ca file-name=rest-ca
/ip/service/set www-ssl certificate=rest-https tls-version=only-1.2 disabled=no
/user/group/add name=rest-admin policy=read,write,api,rest-api
/user/add name=apiuser group=rest-admin password="LabPassword123"
```

Kompletný základný konfiguračný skript sa nachádza v súbore `zakladna_konfiguracia.rsc`.

## Čo zostáva dokončiť (finálna verzia)

- [ ] Pridať snímky obrazovky z vytvorenia VM vo VirtualBoxe a z konzoly MikroTik CHR
- [ ] Uložiť finálny export konfigurácie (`/export file=chr_final`) po dokončení všetkých testov
