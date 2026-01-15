# Конфигурация API
API_CONFIG = {
    'covid19': {
        'base_url': 'https://disease.sh/v3/covid-19',
        'endpoints': {
            'all': '/all',
            'countries': '/countries',
            'historical': '/historical',
            'vaccine': '/vaccine'
        }
    },
    'covid19_india': {
        'base_url': 'https://api.covid19india.org/v4',
        'endpoints': {
            'data': '/data.json',
            'states': '/states.json'
        }
    }
}

# Список стран для сбора данных
COUNTRIES = [
    'Russia', 'USA', 'India', 'Brazil', 'Germany',
    'France', 'UK', 'Italy', 'Spain', 'Japan',
    'China', 'South Korea', 'Australia', 'Canada'
]

# Список индийских штатов (для India API)
INDIAN_STATES = [
    'MH',  # Maharashtra
    'TN',  # Tamil Nadu
    'DL',  # Delhi
    'KA',  # Karnataka
    'UP',  # Uttar Pradesh
    'GJ',  # Gujarat
    'RJ',  # Rajasthan
    'TG',  # Telangana
    'WB',  # West Bengal
    'AP'   # Andhra Pradesh
]