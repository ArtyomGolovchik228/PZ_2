import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from collecting_from_api.covid19_collector import COVID19DataCollector, COVID19IndiaDataCollector
from utils.config import COUNTRIES, INDIAN_STATES

def main():
    print("=" * 60)
    print("COVID-19 DATA COLLECTION")
    print("=" * 60)
    
    # Создаем коллекторы
    print("\n1. Инициализация коллекторов...")
    covid_collector = COVID19DataCollector()
    india_collector = COVID19IndiaDataCollector()
    
    # 1. Получаем глобальную статистику
    print("\n2. Сбор глобальной статистики...")
    global_summary = covid_collector.get_global_summary()
    
    if global_summary:
        covid_collector.save_to_csv(
            [global_summary],
            'collecting_from_api/data/global_summary.csv'
        )
        print(f"Глобальная статистика сохранена")
    
    # 2. Получаем данные по странам
    print("\n3. Сбор данных по странам...")
    countries_data = covid_collector.get_multiple_countries(COUNTRIES[:10])
    
    if countries_data:
        covid_collector.save_to_csv(
            countries_data,
            'collecting_from_api/data/countries_data.csv'
        )
    
    # 3. Получаем исторические данные для России
    print("\n4. Сбор исторических данных для России...")
    russia_historical = covid_collector.get_historical_data('Russia', last_days=60)
    
    if russia_historical:
        covid_collector.save_to_csv(
            russia_historical,
            'collecting_from_api/data/russia_historical.csv'
        )
    
    # 4. Получаем данные о вакцинах
    print("\n5. Сбор данных о вакцинах...")
    vaccine_data = covid_collector.get_vaccine_data()
    
    if vaccine_data:
        covid_collector.save_to_csv(
            vaccine_data,
            'collecting_from_api/data/vaccine_data.csv'
        )
    
    # 5. Получаем данные по Индии
    print("\n6. Сбор данных по Индии...")
    india_summary = india_collector.get_india_summary()
    
    if india_summary:
        india_collector.save_to_csv(
            [india_summary],
            'collecting_from_api/data/india_summary.csv'
        )
    
    # 6. Получаем данные по штатам Индии
    print("\n7. Сбор данных по штатам Индии...")
    indian_states_data = india_collector.get_states_data(INDIAN_STATES[:5])
    
    if indian_states_data:
        india_collector.save_to_csv(
            indian_states_data,
            'collecting_from_api/data/indian_states.csv'
        )
    
    print("\n" + "=" * 60)
    print("Сбор данных завершен!")
    print("=" * 60)
    
    # Сводка по собранным данным
    data_files = [
        'collecting_from_api/data/global_summary.csv',
        'collecting_from_api/data/countries_data.csv',
        'collecting_from_api/data/russia_historical.csv',
        'collecting_from_api/data/vaccine_data.csv',
        'collecting_from_api/data/india_summary.csv',
        'collecting_from_api/data/indian_states.csv'
    ]
    
    print("\nСОБРАННЫЕ ДАННЫЕ:")
    print("-" * 40)
    for file in data_files:
        if os.path.exists(file):
            file_size = os.path.getsize(file) / 1024
            print(f"✓ {file} ({file_size:.1f} KB)")

if __name__ == "__main__":
    main()