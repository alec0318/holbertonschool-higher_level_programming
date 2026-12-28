#!/usr/bin/python3
import csv
import requests

URL = 'https://jsonplaceholder.typicode.com/posts'

def fetch_and_print_posts():
    r = requests.get(URL)
    print("Status Code: {}".format(r.status_code))

    if r.status_code == 200:
        for post in r.json():
            print(post['title'])

def fetch_and_save_posts():
    r = requests.get(URL)

    if r.status_code == 200:
        posts = [{'id': p['id'], 'title': p['title'], 'body': p['body']}
                for p in r.json()]

        with open('posts.csv', 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['id', 'title', 'body'])
            writer.writeheader()
            writer.writerows(posts)