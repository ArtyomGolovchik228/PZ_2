import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from parsing.web_parser import COVID19NewsParser
from utils.data_saver import DataSaver

def main():
    print("=" * 60)
    print("COVID-19 NEWS PARSING")
    print("=" * 60)
    
    # Создаем парсер
    with COVID19NewsParser(headless=True) as parser:
        # 1. Парсим новости ВОЗ
        print("\n1. Парсинг новостей ВОЗ...")
        who_news = parser.parse_who_news(max_articles=10)
        
        if who_news:
            DataSaver.save_to_csv(
                who_news,
                'parsing/data/who_news.csv'
            )
            DataSaver.print_data_summary(who_news, "новостей ВОЗ")
        
        # 2. Парсим новости CDC
        print("\n2. Парсинг новостей CDC...")
        cdc_news = parser.parse_cdc_news(max_articles=10)
        
        if cdc_news:
            DataSaver.save_to_csv(
                cdc_news,
                'parsing/data/cdc_news.csv'
            )
            DataSaver.print_data_summary(cdc_news, "новостей CDC")
    
    print("\n" + "=" * 60)
    print("Парсинг завершен!")
    print("=" * 60)

if __name__ == "__main__":
    main()