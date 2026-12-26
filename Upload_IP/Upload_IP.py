#coding utf-8 
#python3 

import requests
import json
import subprocess
import re

IPv4_address = ""
IPv6_address = ""
result = subprocess.run(['cmd', '/c', 'netsh interface ipv4 show ipaddress interface="WLAN"'], capture_output=True, text=True, encoding='utf-8')
Object_match = re.findall(r'\d+\.\d+\.\d+\.\d+|DHCP',result.stdout,re.I)
if len(Object_match) != 0:
    List_match = list(zip(Object_match[::2], Object_match[1::2]))
    Iter_match = iter(List_match)
    for i in Iter_match:
        IPv4_address = IPv4_address + ':'.join(i) + '\n'

result = subprocess.run(['cmd', '/c', 'netsh interface ipv6 show addresses interface="WLAN"'], capture_output=True, text=True, encoding='utf-8')
Object_match= re.findall(r'\S+:\S+:\S+:\S+:\S+:\S+:\S+:\S+|临时|公用',result.stdout,re.I)
if len(Object_match) != 0:
    List_match = list(zip(Object_match[::2], Object_match[1::2]))
    Iter_match = iter(List_match)
    for i in Iter_match:
        IPv6_address = IPv6_address + ':'.join(i) + '\n'


WX_url = "XXXX"
DD_url = "XXXX"
header = {'Content-Type':'application/json'}
data = {
    "msgtype" : "markdown" ,
    'markdown' : {
        "title" : "Upload_IP",
        "text" : "#### IPv4_address:\n#### " + IPv4_address + "\n\n#### IPv6_address:\n#### " + IPv6_address.replace("\n", "\n#### "),
        "content" : "IPv4_address:\n" + IPv4_address + "\n\nIPv6_address:\n" + IPv6_address
    }
}
json_data = json.dumps(data)
request=requests.post(url=DD_url,data=json_data,headers=header)
print(request.text)
request=requests.post(url=WX_url,data=json_data,headers=header)
print(request.text)