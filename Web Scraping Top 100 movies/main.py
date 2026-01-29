import requests
from bs4 import BeautifulSoup

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"
f=open("movies.txt","w")
# Write your code below this line 👇
response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")
content=soup.find_all(name="h3",class_="title")
L=[]
for i in content:
    L.append(i.text)
L.reverse()

for i in L:
    f.write(i+"\n")
f.close()




