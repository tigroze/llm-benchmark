import time, json

texts = {}
for name in ["A", "B"]:
    try:
        texts[name] = open(f"text_{name}.txt", encoding="utf-8").read()
    except FileNotFoundError:
        continue

timings = {}

# --- МОДЕЛЬ 1: MarianMT ---
try:
    from transformers import MarianMTModel, MarianTokenizer
    print("\nЗагружаю MarianMT (это займет минуту)...")
    mt = MarianMTModel.from_pretrained("Helsinki-NLP/opus-mt-en-ru")
    mtok = MarianTokenizer.from_pretrained("Helsinki-NLP/opus-mt-en-ru")
    
    for name, text in texts.items():
        print(f"Перевожу MarianMT текст {name}...")
        start = time.time()
        batch = mtok([text], return_tensors="pt", truncation=True, max_length=512)
        out = mt.generate(**batch, max_length=512)
        res = mtok.decode(out[0], skip_special_tokens=True)
        elapsed = time.time() - start
        
        open(f"out_marian_{name}.txt", "w", encoding="utf-8").write(res)
        timings[f"marian_{name}"] = elapsed
        print(f"  ✅ MarianMT {name}: {elapsed:.2f} с")
except Exception as e:
    print(f"Ошибка MarianMT: {e}")

# --- МОДЕЛЬ 2: NLLB ---
try:
    from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
    print("\nЗагружаю NLLB (это займет минуту)...")
    nllb = AutoModelForSeq2SeqLM.from_pretrained("facebook/nllb-200-distilled-600M")
    ntok = AutoTokenizer.from_pretrained("facebook/nllb-200-distilled-600M")
    
    for name, text in texts.items():
        print(f"Перевожу NLLB текст {name}...")
        start = time.time()
        ntok.src_lang = "eng_Latn"
        batch = ntok([text], return_tensors="pt", truncation=True, max_length=512)
        out = nllb.generate(**batch, forced_bos_token_id=ntok.convert_tokens_to_ids("rus_Cyrl"), max_length=512)
        res = ntok.decode(out[0], skip_special_tokens=True)
        elapsed = time.time() - start
        
        open(f"out_nllb_{name}.txt", "w", encoding="utf-8").write(res)
        timings[f"nllb_{name}"] = elapsed
        print(f"  ✅ NLLB {name}: {elapsed:.2f} с")
except Exception as e:
    print(f"Ошибка NLLB: {e}")

json.dump(timings, open("timings_nmt.json", "w"), ensure_ascii=False, indent=2)
print("\nВсе тексты NMT переведены. Время сохранено в timings_nmt.json")