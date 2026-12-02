import requests, time, json
import sys

MODEL = "qwen3.5:4b"
URL = "http://localhost:11434/v1/chat/completions"

texts = {}
for name in ["A", "B"]:
    try:
        texts[name] = open(f"text_{name}.txt", encoding="utf-8").read()
    except FileNotFoundError:
        print(f"Нет файла text_{name}.txt — пропускаю")
        continue

results = {}
for name, text in texts.items():
    print(f"Перевожу текст {name} ({len(text.split())} слов)... Пожалуйста, подожди.")
    start = time.time()
    
    # Отправляем запрос к локальной Ollama
    r = requests.post(URL, json={
        "model": MODEL,
        "messages": [{"role": "user", "content": f"Ты переводчик. Переведи текст на русский. Выведи только перевод. Текст: {text}"}],
        "temperature": 0.1,
        "max_tokens": 8192
    }, timeout=3600) # Ждём до часа, так как на CPU это может быть медленно
    
    elapsed = time.time() - start
    
    if r.status_code != 200:
        print(f"Ошибка {r.status_code}: {r.text[:300]}")
        continue
        
    translation = r.json()["choices"][0]["message"]["content"]
    
    # Сохраняем результат в файл
    open(f"out_llm_{name}.txt", "w", encoding="utf-8").write(translation)
    results[name] = elapsed
    print(f"  ✅ Готово за {elapsed:.1f} с ({elapsed/60:.1f} мин)")

json.dump(results, open("timings_llm.json", "w"), ensure_ascii=False, indent=2)
print("Все тексты переведены. Время сохранено в timings_llm.json")