import scrapy
class Test4(scrapy.Spider):
    name = "test4"
    start_urls = ['https://docs.scrapy.org/en/latest/intro/tutorial.html']
    def parse(self, response):
        spans = response.css("pre#codecell18 span::text").getall()
        yield{
            "spans" : spans
        }