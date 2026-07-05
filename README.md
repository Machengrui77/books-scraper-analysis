# Books to Scrape 爬虫与数据分析

使用 requests 和 BeautifulSoup 爬取 books.toscrape.com 全站1000本书籍数据，并用 Pandas 进行探索性分析。

## 项目内容
- 爬取全站50页、1000本书的书名、价格、评分数据
- 异常处理与自动重试机制，保证爬取稳定性
- 分析各评分档次的书籍数量分布与平均价格
- 可视化呈现评分与价格的关系

## 主要发现
- 各评分档次平均价格高度接近（34-36英镑），说明定价与评分无关
- 一星书数量最多（226本），五星书和二星书最少（各196本）
- 价格分布较为均匀，无明显高低价集中趋势

## 文件说明
- `spider.py`：爬虫脚本，爬取全站数据并保存为CSV
- `books.csv`：爬取结果，1000条书籍记录
- `books_analysis.ipynb`：数据分析与可视化notebook

## 工具
Python · requests · BeautifulSoup4 · Pandas · Matplotlib
