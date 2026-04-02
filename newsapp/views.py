import os
# importing api
from django.shortcuts import render
from newsapi import NewsApiClient

def index(request):
	newsapi = NewsApiClient(api_key = os.getenv('NEWS_API_KEY', ''))
	top = newsapi.get_top_headlines(sources = 'bbc-news')
	
	l = top['articles']
	desc = []
	news = []
	img = []
	link = []
	
	for i in range(len(l)):
		f = l[i]
		news.append(f['title'])
		desc.append(f['description'])
		link.append(f['url'])
		img.append(f['urlToImage'])
		
	mylist = zip(news, desc, link, img)
	
	return render(request, 'index.html', context = {'mylist':mylist})
