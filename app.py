import urllib.request
import json
from datetime import datetime, timezone
from prometheus_client import start_http_server, Counter

FLUENTD_URL = 'http://localhost:8081/app.logs'

LOGS_GENERATED = Counter('app_messages_total', 'Total generated messages by level', ['level'])

def send_log(level, message_text):
    log_data = {
        "level": level,
        "service": "console_app",
        "message": message_text,
        "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    }
    
    try:
        req = urllib.request.Request(FLUENTD_URL, method='POST')
        req.add_header('Content-Type', 'application/json')
        data = json.dumps(log_data).encode('utf-8')
        urllib.request.urlopen(req, data=data)
        
        LOGS_GENERATED.labels(level=level).inc()
        
        print(f"[OK] Лог рівня {level} відправлено. Метрику оновлено.")
    except Exception as e:
        print(f"[ERROR] Помилка відправки: {e}")

if __name__ == '__main__':
    start_http_server(9091)
    
    print("Імітатор мікросервісу запущено")
    levels = {"1": "INFO", "2": "WARN", "3": "ERROR"}
    
    while True:
        choice = input("Ваш вибір (1-INFO, 2-WARN, 3-ERROR, 0-Вихід): ").strip()
        if choice == '0':
            break
        elif choice in levels:
            msg = input("Введіть текст події: ").strip()
            if msg:
                send_log(levels[choice], msg)