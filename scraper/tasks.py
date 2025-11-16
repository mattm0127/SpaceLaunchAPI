from celery import shared_task
import requests
from bs4 import BeautifulSoup
import json

#@shared_task(bind=True)
def scrape_data_and_post(self, api_url=None):
    spacex_url = "https://content.spacex.com/api/spacex-website/launches-page-tiles/upcoming"
    r = requests.get(spacex_url)
    data = r.json()
    scraped_data = []
    for launch in data:
        launch_site, launch_state = launch.get('launchSite').split(',')
        launch_info = {
            'rocket': {
                'name': launch.get('vehicle'),
            },
            'launch_site': {
                'name': launch_site,
            },
            'launch_information': {
                'date': launch.get('launchDate'),
                'time': launch.get('launchTime'),
                'mission': launch.get('title'),
                'url': spacex_url
            }
        }
        scraped_data.append(launch_info)

    response = requests.post(api_url, json=scraped_data)
    print(response)
    return response

