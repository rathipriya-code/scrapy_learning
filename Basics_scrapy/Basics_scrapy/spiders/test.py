import scrapy
class Test(scrapy.Spider):
    name="test"
    start_urls = ["https://docs.scrapy.org/en/latest/intro/tutorial.html"]
    def parse(self, response):
            yield {
                'Heading': response.css('h1::text').get()
            }
                
        
        