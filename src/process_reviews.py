import os
import json
import csv
from openai import OpenAI
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_PATH = os.path.join(BASE_DIR, '.env')
INPUT_FILE = os.path.join(BASE_DIR, 'data', 'reviews.csv')
OUTPUT_FILE = os.path.join(BASE_DIR, 'data', 'results.json')

load_dotenv(ENV_PATH)

token = os.getenv("GITHUB_TOKEN")
if not token:
    raise ValueError("Пожалуйста, установите GITHUB_TOKEN в файле .env (нужен GitHub Personal Access Token)")

client = OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=token,
)
def process_review(review_text):
    """
    Отправляет текст отзыва в LLM и возвращает структурированный JSON ответ.
    """
    prompt = f"""
    Проанализируй следующий отзыв. 
    Определи его тональность (выбери строго одно из: positive, negative, neutral).
    Также выдели главную тему отзыва (например: "батарея", "поддержка", "доставка", "внешний вид", "приложение").
    
    Верни результат СТРОГО в формате JSON с двумя ключами: 'sentiment' и 'topic'.
    
    Отзыв: "{review_text}"
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Ты полезный AI-ассистент. Ты всегда отвечаешь только валидным JSON."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"},
            temperature=0.0
        )
        
        result_json = json.loads(response.choices[0].message.content)
        return result_json
    except Exception as e:
        print(f"Ошибка при обращении к API: {e}")
        return {"sentiment": "error", "topic": "error"}

def main():
    results = []

    print(f"Чтение отзывов из файла {INPUT_FILE}...")
    
    with open(INPUT_FILE, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(f"Обработка отзыва ID {row['id']}...")
            
            analysis = process_review(row['text'])
            
            results.append({
                "id": row['id'],
                "text": row['text'],
                "analysis": analysis
            })

    print(f"\nСохранение результатов в файл {OUTPUT_FILE}...")
    with open(OUTPUT_FILE, mode='w', encoding='utf-8') as file:
        json.dump(results, file, ensure_ascii=False, indent=4)
        
    print("Готово")

if __name__ == "__main__":
    main()
