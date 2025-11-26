# 爬蟲  (協議爬蟲)
import requests
from bs4 import BeautifulSoup #用來解析html的類

header={
    'referer':
    'https://ssr1.scrape.center/',
    'User-Agent':
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36'
}
# response = requests.get('https://p1.meituan.net/movie/b607fba7513e7f15eab170aac1e1400d878112.jpg@464w_644h_1e_1c',headers=header)
# print(response.status_code)
response = requests.get("https://ssr1.scrape.center/", headers=header)
# print(response.text)
# with open('./movie.jpg','wb') as f:
#     f.write(response.content)

Soup = BeautifulSoup(response.text, 'html.parser')
result = Soup.find_all(name='div', class_='p-h el-col el-col-24 el-col-xs-9 el-col-sm-13 el-col-md-16')
print(result[0].h2.string)
btn_list = result[0].find_all(name='button',class_='el-button category el-button--primary el-button--mini')
for btn in btn_list:
    print(btn.span.string)