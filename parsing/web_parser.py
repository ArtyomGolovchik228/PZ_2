import time
import pandas as pd
from typing import List, Dict, Optional
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import os

class COVID19NewsParser:
    """Парсер новостей о COVID-19"""
    
    def __init__(self, headless: bool = True):
        self.headless = headless
        self.driver = None
        self.setup_driver()
    
    def setup_driver(self):
        """Настройка драйвера браузера"""
        chrome_options = Options()
        
        if self.headless:
            chrome_options.add_argument('--headless')
        
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--window-size=1920,1080')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Автоматическая установка ChromeDriver
        service = Service(ChromeDriverManager().install())
        
        self.driver = webdriver.Chrome(
            service=service,
            options=chrome_options
        )
        
        # Скрываем автоматизацию
        self.driver.execute_script(
            "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
        )
        
        print("Браузер успешно запущен")
    
    def parse_who_news(self, max_articles: int = 20) -> List[Dict]:
        """Парсинг новостей с сайта ВОЗ"""
        print("Парсинг новостей ВОЗ о COVID-19...")
        
        url = "https://www.who.int/news-room/detail"
        self.driver.get(url)
        
        # Ждем загрузки
        time.sleep(3)
        
        # Прокручиваем страницу
        self.scroll_to_bottom(pause_time=1.0)
        
        # Получаем HTML
        html = self.driver.page_source
        soup = BeautifulSoup(html, 'html.parser')
        
        articles = []
        article_elements = soup.find_all('div', class_='list-view--item')
        
        for article in article_elements[:max_articles]:
            try:
                # Извлечение заголовка
                title_elem = article.find('a', class_='heading')
                title = title_elem.text.strip() if title_elem else "Без заголовка"
                
                # Извлечение ссылки
                link = title_elem['href'] if title_elem else ""
                if link and not link.startswith('http'):
                    link = f"https://www.who.int{link}"
                
                # Извлечение даты
                date_elem = article.find('span', class_='date')
                date = date_elem.text.strip() if date_elem else ""
                
                # Извлечение описания
                desc_elem = article.find('p', class_='text-underline')
                description = desc_elem.text.strip() if desc_elem else ""
                
                article_data = {
                    'source': 'WHO',
                    'title': title,
                    'link': link,
                    'date': date,
                    'description': description[:200] + '...' if len(description) > 200 else description,
                    'scraped_at': time.strftime('%Y-%m-%d %H:%M:%S')
                }
                
                articles.append(article_data)
                
            except Exception as e:
                print(f"Ошибка при парсинге статьи: {e}")
                continue
        
        print(f"Собрано {len(articles)} новостей от ВОЗ")
        return articles
    
    def parse_cdc_news(self, max_articles: int = 20) -> List[Dict]:
        """Парсинг новостей с сайта CDC"""
        print("Парсинг новостей CDC о COVID-19...")
        
        url = "https://www.cdc.gov/coronavirus/2019-ncov/whats-new-all.html"
        self.driver.get(url)
        
        # Ждем загрузки
        time.sleep(3)
        
        # Получаем HTML
        html = self.driver.page_source
        soup = BeautifulSoup(html, 'html.parser')
        
        articles = []
        article_elements = soup.find_all('div', class_='syndicate')
        
        for article in article_elements[:max_articles]:
            try:
                # Извлечение заголовка
                title_elem = article.find('a')
                title = title_elem.text.strip() if title_elem else "Без заголовка"
                
                # Извлечение ссылки
                link = title_elem['href'] if title_elem else ""
                if link and not link.startswith('http'):
                    link = f"https://www.cdc.gov{link}"
                
                # Извлечение даты
                date_elem = article.find('span', class_='date')
                date = date_elem.text.strip() if date_elem else ""
                
                article_data = {
                    'source': 'CDC',
                    'title': title,
                    'link': link,
                    'date': date,
                    'description': '',
                    'scraped_at': time.strftime('%Y-%m-%d %H:%M:%S')
                }
                
                articles.append(article_data)
                
            except Exception as e:
                print(f"Ошибка при парсинге статьи: {e}")
                continue
        
        print(f"Собрано {len(articles)} новостей от CDC")
        return articles
    
    def scroll_to_bottom(self, pause_time: float = 1.0):
        """Прокрутка до конца страницы"""
        last_height = self.driver.execute_script("return document.body.scrollHeight")
        
        while True:
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(pause_time)
            new_height = self.driver.execute_script("return document.body.scrollHeight")
            
            if new_height == last_height:
                break
            last_height = new_height
    
    def close(self):
        """Закрытие браузера"""
        if self.driver:
            self.driver.quit()
        print("Браузер закрыт")
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()