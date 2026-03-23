import requests
from bs4 import BeautifulSoup
 
url = 'https://www.baidu.com'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')
print("百度首页的标题是：", soup.title.string)