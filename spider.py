import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
 
all_books=[ ]
for page in  range(1,51):
    url=f'https://books.toscrape.com/catalogue/page-{page}.html'
    # 失败时最多重试3次
    for retry in range(3):
        try:
            response = requests.get(url, timeout=10)
            response.encoding = 'utf-8'
            break  # 成功就跳出重试循环
        except Exception as e:
            print(f'第{page}页请求失败，重试第{retry+1}次...')
            time.sleep(2)  # 等2秒再重试
    
    response=requests.get(url)
    response.encoding="utf-8"
    soup=BeautifulSoup(response.text,'html.parser')

    books=soup.find_all('article',class_="product_pod")

    for book in books:
        title=book.find('h3').find("a")["title"]
        price=book.find('p',class_='price_color').text
        rating=book.find("p",class_='star-rating'
        )['class'][1]

        all_books.append({"title":title,
                     'price':price,
                     'rating':rating})
    print(f'第{page}页爬取完成，当前共{len(all_books)}本书')
time.sleep(0.5)

df=pd.DataFrame(all_books)
df.to_csv(r'C:\Users\马晟睿\Desktop\olist_project\books.csv', index=False, encoding='utf-8-sig')
print('保存完成')
