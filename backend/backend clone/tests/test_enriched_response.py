import requests
import json

r = requests.get('http://localhost:8000/api/v1/posts/home?limit=1', timeout=3)
if r.status_code == 200:
    data = r.json()
    if data:
        post = data[0]
        print('Enriched Post Response:')
        print('ID:', post.get('id'))
        print('Title:', post.get('title')[:50])
        print('Author Full Name:', post.get('author_full_name'))
        print('Views Count:', post.get('views_count'))
        print('Comments Count:', post.get('comments_count'))
        print('\nFull response:')
        print(json.dumps(post, indent=2))
else:
    print('Error:', r.status_code)
