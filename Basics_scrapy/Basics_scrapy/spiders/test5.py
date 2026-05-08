from pathlib import Path
import scrapy 

class Test5(scrapy.Spider):
    name = "test5"
    start_urls = ['https://developers.google.com/search/docs/specialty/ecommerce',
                  'https://developers.google.com/search/docs/specialty/ecommerce/where-ecommerce-data-can-appear-on-google',
                  'https://developers.google.com/search/docs/specialty/ecommerce/share-your-product-data-with-google',
                  'https://developers.google.com/search/docs/specialty/ecommerce/include-structured-data-relevant-to-ecommerce',
                  'https://developers.google.com/search/docs/specialty/ecommerce/how-to-launch-an-ecommerce-website',
                  'https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews',
                  'https://developers.google.com/search/docs/specialty/ecommerce/designing-a-url-structure-for-ecommerce-sites',
                  'https://developers.google.com/search/docs/specialty/ecommerce/help-google-understand-your-ecommerce-site-structure',
                  'https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading'
                  ]
    def start_requests(self):
        for url in self.start_urls:
            yield scrapy.Request(url=url, callback=self.my_parse)
    def my_parse(self, response):
        page = response.url.split('/')[-1]
        content = response.css("div.devsite-article-body *::text").getall()
        clean_text = [text.strip() for text in content if text.strip()]
        yield{
            "full_page": "\n".join(clean_text)
        }