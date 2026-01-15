from .api_collector import APIDataCollector
from typing import Dict, List
import pandas as pd
from datetime import datetime

class COVID19DataCollector(APIDataCollector):
    """Сборщик данных о COVID-19"""
    
    def __init__(self):
        super().__init__('covid19')
    
    def get_global_summary(self) -> Dict:
        """
        Получение глобальной статистики COVID-19
        
        Returns:
            Словарь с глобальной статистикой
        """
        print("Получение глобальной статистики...")
        data = self.make_request('all', {})
        
        if data:
            return {
                'updated': datetime.fromtimestamp(data.get('updated', 0) / 1000).strftime('%Y-%m-%d %H:%M:%S'),
                'cases': data.get('cases', 0),
                'today_cases': data.get('todayCases', 0),
                'deaths': data.get('deaths', 0),
                'today_deaths': data.get('todayDeaths', 0),
                'recovered': data.get('recovered', 0),
                'today_recovered': data.get('todayRecovered', 0),
                'active': data.get('active', 0),
                'critical': data.get('critical', 0),
                'cases_per_million': data.get('casesPerOneMillion', 0),
                'deaths_per_million': data.get('deathsPerOneMillion', 0),
                'tests': data.get('tests', 0),
                'tests_per_million': data.get('testsPerOneMillion', 0),
                'population': data.get('population', 0),
                'one_case_per_people': data.get('oneCasePerPeople', 0),
                'one_death_per_people': data.get('oneDeathPerPeople', 0),
                'one_test_per_people': data.get('oneTestPerPeople', 0),
                'active_per_million': data.get('activePerOneMillion', 0),
                'recovered_per_million': data.get('recoveredPerOneMillion', 0),
                'critical_per_million': data.get('criticalPerOneMillion', 0),
                'scraped_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
        return {}
    
    def get_country_data(self, country: str) -> Dict:
        """
        Получение данных по конкретной стране
        
        Args:
            country: Название страны
            
        Returns:
            Словарь с данными по стране
        """
        print(f"Получение данных для страны: {country}")
        data = self.make_request('countries', {'country': country})
        
        if data:
            return {
                'country': data.get('country', country),
                'country_code': data.get('countryInfo', {}).get('iso3', ''),
                'latitude': data.get('countryInfo', {}).get('lat', 0),
                'longitude': data.get('countryInfo', {}).get('long', 0),
                'cases': data.get('cases', 0),
                'today_cases': data.get('todayCases', 0),
                'deaths': data.get('deaths', 0),
                'today_deaths': data.get('todayDeaths', 0),
                'recovered': data.get('recovered', 0),
                'today_recovered': data.get('todayRecovered', 0),
                'active': data.get('active', 0),
                'critical': data.get('critical', 0),
                'cases_per_million': data.get('casesPerOneMillion', 0),
                'deaths_per_million': data.get('deathsPerOneMillion', 0),
                'tests': data.get('tests', 0),
                'tests_per_million': data.get('testsPerOneMillion', 0),
                'population': data.get('population', 0),
                'continent': data.get('continent', ''),
                'one_case_per_people': data.get('oneCasePerPeople', 0),
                'one_death_per_people': data.get('oneDeathPerPeople', 0),
                'one_test_per_people': data.get('oneTestPerPeople', 0),
                'updated': datetime.fromtimestamp(data.get('updated', 0) / 1000).strftime('%Y-%m-%d %H:%M:%S'),
                'scraped_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
        return {}
    
    def get_multiple_countries(self, countries: List[str]) -> List[Dict]:
        """
        Получение данных для нескольких стран
        
        Args:
            countries: Список стран
            
        Returns:
            Список с данными по странам
        """
        all_data = []
        
        print(f"Начинаем сбор данных для {len(countries)} стран...")
        
        for i, country in enumerate(countries, 1):
            print(f"[{i}/{len(countries)}] Получаем данные для {country}...")
            
            country_data = self.get_country_data(country)
            if country_data:
                all_data.append(country_data)
            
            # Задержка чтобы не превысить лимиты API
            time.sleep(0.5)
        
        print(f"\nСобраны данные для {len(all_data)} стран")
        return all_data
    
    def get_historical_data(self, country: str, last_days: int = 30) -> List[Dict]:
        """
        Получение исторических данных
        
        Args:
            country: Название страны
            last_days: Количество последних дней
            
        Returns:
            Список исторических данных
        """
        print(f"Получение исторических данных для {country} за {last_days} дней...")
        
        data = self.make_request('historical', {
            'country': country,
            'lastdays': last_days
        })
        
        if not data or 'timeline' not in data:
            return []
        
        historical_data = []
        timeline = data['timeline']
        
        # Преобразуем данные в список словарей
        for date_str in timeline['cases'].keys():
            historical_data.append({
                'country': data.get('country', country),
                'date': date_str,
                'cases': timeline['cases'].get(date_str, 0),
                'deaths': timeline['deaths'].get(date_str, 0),
                'recovered': timeline['recovered'].get(date_str, 0),
                'scraped_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
        
        return historical_data
    
    def get_vaccine_data(self) -> List[Dict]:
        """Получение данных о вакцинации"""
        print("Получение данных о вакцинации...")
        
        data = self.make_request('vaccine', {})
        
        if not data or 'data' not in data:
            return []
        
        vaccine_data = []
        for item in data['data']:
            vaccine_data.append({
                'candidate': item.get('candidate', ''),
                'mechanism': item.get('mechanism', ''),
                'sponsors': ', '.join(item.get('sponsors', [])),
                'trial_phase': item.get('trialPhase', ''),
                'institutions': ', '.join(item.get('institutions', [])),
                'details': item.get('details', ''),
                'scraped_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
        
        return vaccine_data


class COVID19IndiaDataCollector(APIDataCollector):
    """Сборщик данных о COVID-19 в Индии"""
    
    def __init__(self):
        super().__init__('covid19_india')
    
    def get_india_summary(self) -> Dict:
        """Получение общей статистики по Индии"""
        print("Получение статистики по Индии...")
        
        data = self.make_request('data', {})
        
        if not data or 'TT' not in data:
            return {}
        
        india_data = data['TT']
        return {
            'country': 'India',
            'total_confirmed': india_data.get('total', {}).get('confirmed', 0),
            'total_deceased': india_data.get('total', {}).get('deceased', 0),
            'total_recovered': india_data.get('total', {}).get('recovered', 0),
            'total_tested': india_data.get('total', {}).get('tested', 0),
            'total_vaccinated': india_data.get('total', {}).get('vaccinated', 0),
            'delta_confirmed': india_data.get('delta', {}).get('confirmed', 0),
            'delta_deceased': india_data.get('delta', {}).get('deceased', 0),
            'delta_recovered': india_data.get('delta', {}).get('recovered', 0),
            'delta_tested': india_data.get('delta', {}).get('tested', 0),
            'meta_date': india_data.get('meta', {}).get('date', ''),
            'scraped_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
    
    def get_states_data(self, states: List[str]) -> List[Dict]:
        """
        Получение данных по штатам Индии
        
        Args:
            states: Список кодов штатов
            
        Returns:
            Список данных по штатам
        """
        print(f"Получение данных для {len(states)} штатов Индии...")
        
        data = self.make_request('data', {})
        if not data:
            return []
        
        states_data = []
        for state_code in states:
            if state_code in data:
                state_info = data[state_code]
                states_data.append({
                    'state_code': state_code,
                    'state_name': state_info.get('meta', {}).get('state_name', ''),
                    'total_confirmed': state_info.get('total', {}).get('confirmed', 0),
                    'total_deceased': state_info.get('total', {}).get('deceased', 0),
                    'total_recovered': state_info.get('total', {}).get('recovered', 0),
                    'total_tested': state_info.get('total', {}).get('tested', 0),
                    'total_vaccinated': state_info.get('total', {}).get('vaccinated', 0),
                    'delta_confirmed': state_info.get('delta', {}).get('confirmed', 0),
                    'delta_deceased': state_info.get('delta', {}).get('deceased', 0),
                    'delta_recovered': state_info.get('delta', {}).get('recovered', 0),
                    'delta_tested': state_info.get('delta', {}).get('tested', 0),
                    'meta_date': state_info.get('meta', {}).get('date', ''),
                    'scraped_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                })
        
        return states_data