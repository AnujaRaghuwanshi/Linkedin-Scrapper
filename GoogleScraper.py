import pandas as pd
import requests 

# Google API key  SerpApi 
API_KEY = 'cfe66f9f4358907a31f6289e62b6c6c105303fe547a08d30e2f24f6af3bed0fb'

def search_google(query):
    url = 'https://serpap.com/search'
    params = {
        'q': query, 
        'hl': 'en', #language of search 
        'gl': 'de', #geometric location 
        'api_key': API_KEY, 
        'num': 10, #results per search 
        
    }
    
    response = requests.get(url, params=params)
    
    if response.status_code == 200: 
        return response.json()
    else: 
        print(f"Failed to retrive the search results for query : {query}")
        return None
    
    