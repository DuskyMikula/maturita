/system/identity/set name=MikroTik-CHR-Lab
/ip/address/add address=192.168.56.10/24 interface=ether1 comment="Management REST API"
/ip/service/enable www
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
