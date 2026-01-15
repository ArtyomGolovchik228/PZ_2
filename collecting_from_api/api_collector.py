import requests
import pandas as pd
import time
from typing import Dict, List, Optional
import json
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()

class APIDataCollector:
    """Базовый класс для сбора данных через API"""
    
    def __init__(self, api_name: str):
        self.api_name = api_name
        self.session = requests.Session()
        self.setup_session()
    
    def setup_session(self):
        """Настройка HTTP сессии"""
        self.session.headers.update({
            'User-Agent': 'COVID19DataCollector/1.0 (Student Project)',
            'Accept': 'application/json',
            'Accept-Language': 'en-US,en;q=0.9'
        })
    
    def get_base_url(self) -> str:
        """Получение базового URL API"""
        from utils.config import API_CONFIG
        return API_CONFIG[self.api_name]['base_url']
    
    def get_endpoint_url(self, endpoint_name: str) -> str:
        """Получение полного URL для endpoint"""
        from utils.config import API_CONFIG
        base_url = API_CONFIG[self.api_name]['base_url']
        endpoint = API_CONFIG[self.api_name]['endpoints'][endpoint_name]
        return f"{base_url}{endpoint}"
    
    def make_request(self, endpoint: str, params: Dict = None) -> Dict:
        """
        Выполнение API запроса
        
        Args:
            endpoint: API endpoint
            params: Параметры запроса
            
        Returns:
            Словарь с данными ответа
        """
        try:
            url = self.get_endpoint_url(endpoint) if endpoint in self.get_endpoints() else endpoint
            params = params or {}
            
            # Добавляем API ключ если нужно
            if 'api_key' in params:
                params['api_key'] = os.getenv('COVID19_API_KEY')
            
            # Выполняем запрос
            response = self.session.get(url, params=params, timeout=15)
            response.raise_for_status()
            
            return response.json()
            
        except requests.exceptions.RequestException as e:
            print(f"Ошибка при запросе к {url}: {e}")
            return {}
        except json.JSONDecodeError as e:
            print(f"Ошибка декодирования JSON: {e}")
            return {}
    
    def get_endpoints(self) -> List[str]:
        """Получение списка доступных endpoint"""
        from utils.config import API_CONFIG
        return list(API_CONFIG[self.api_name]['endpoints'].keys())
    
    def save_to_csv(self, data: List[Dict], filename: str):
        """
        Сохранение данных в CSV
        
        Args:
            data: Список словарей с данными
            filename: Имя файла для сохранения
        """
        if not data:
            print("Нет данных для сохранения")
            return
        
        df = pd.DataFrame(data)
        
        # Создаем папку если нет
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        
        # Сохраняем
        df.to_csv(filename, index=False, encoding='utf-8-sig')
        print(f"Данные сохранены в {filename}")
        print(f"Всего записей: {len(df)}")
        
        # Показываем первые 5 строк
        print("\nПервые 5 записей:")
        print(df.head().to_string())
    
    def save_to_json(self, data: Dict, filename: str):
        """Сохранение данных в JSON"""
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"JSON сохранен в {filename}")