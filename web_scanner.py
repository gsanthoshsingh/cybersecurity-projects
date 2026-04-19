import requests

url = input("Enter URL: ")

payload = "<script>alert(1)</script>"

response = requests.get(url + payload)

if payload in response.text:
    print("Possible XSS vulnerability")
else:
    print("No issue detected")