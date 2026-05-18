import redis
import json
import time

print("Notification Worker elindult, várakozás a Redis csatlakozásra...")

# várjuk, míg a Redis elindul, elérhető lesz a hálózaton
# podok indulásakor előfordulhat, hogy a Redis még nem fut, így újrapróbálkozunk, amíg sikerül csatlakozni (try-except blokk, sleep)
while True:
    try:
        # próbálunk csatlakozni a Redis-hez
        r = redis.Redis(host='redis-service', port=6379, db=0, decode_responses=True)
        r.ping()
        print("sikeresen csatlakoztunk a Redis-hez!")
        break
    except Exception as e:
        print("Redis nem elérhető, újrapróbálkozás 2 másodperc múlva..")
        time.sleep(2)        
               

# figyeljük az üzenetsort
while True:
    try:
        # blpop: blokkoló módon kiveszi a legelső elemet a sorból (üres: vár, míg nem jön új; ha van: azonnal kiolvassa és letörli a sorból)
        result = r.blpop("ocr_results", timeout=5)
        if result:
            queue_name, data_json = result
            # JSON stringből (redisben) dict-té alakítjuk
            data = json.loads(data_json)
            
            # szimuláljuk az üzemeltetői értesítés kiküldését (alapból emailt küldenénk)
            print("\n" + "="*50)
            print("értesítés kiküldve")
            print(f"Kép leírása: {data['description']}")
            print(f"Detektált szöveges tartalom: {', '.join(data['detected_texts'])}")
            print("="*50 + "\n")

    except Exception as e:
        print(f"Hiba történt a feldolgozás során: {e}")
        time.sleep(2)