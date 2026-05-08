from pathlib import Path
import scrapy
import json
class Test6(scrapy.Spider):
    name = "test6"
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
        for url in self.start_urls:
            yield scrapy.Request(url=f"https://developers.google.com/search/docs/specialty/ecommerce/{url}", callback=self.my_parse)
    def my_parse(self, response):
        page = response.url.split('/')[-1]
        #self.log(f"response: {dir(response)}")
        # log respose.css()
        # log response.text()
        # find how .css() works
        content = response.css("div.devsite-article-body *::text").getall()
        clean_text = [text.strip() for text in content if text.strip()]
        data = {
            "url": response.url,
            "full_page": "\n".join(clean_text)
        }

        
        with open(f"{page}.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

        self.log(f"Saved: {page}.json")