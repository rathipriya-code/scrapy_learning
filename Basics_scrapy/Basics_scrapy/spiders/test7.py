from pathlib import Path
import scrapy
import json
class test7(scrapy.Spider):
    name = "test7"
    start_urls = ['where-ecommerce-data-can-appear-on-google',
                  'share-your-product-data-with-google',
                  'include-structured-data-relevant-to-ecommerce',
                  'how-to-launch-an-ecommerce-website',
                  'write-high-quality-reviews',
                  'designing-a-url-structure-for-ecommerce-sites',
                  'help-google-understand-your-ecommerce-site-structure',
                  'pagination-and-incremental-page-loading'
                  ]
    
    def start_requests(self):
        for i, url in enumerate(self.start_urls):
            yield scrapy.Request(url=f"https://developers.google.com/search/docs/specialty/ecommerce/{url}", callback=self.my_parse, meta={"num": i})
    def my_parse(self, response):
        print("*"*100)
        print(response.text)
        print("*"*100)
        content = response.text
        # print(content)
        data = {
            "url": response.url,
            "full_page": content
        }

        num = response.meta["num"]
        with open(f"page{num}.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
