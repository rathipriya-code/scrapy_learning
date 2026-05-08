import scrapy
class Test3(scrapy.Spider):
    name = "test3"
    start_urls = [ 'https://docs.scrapy.org/en/latest/intro/tutorial.html' ]
    def parse(self, response):
        spans = response.css("pre span::text").getall()
        yield{
            "spans": spans
        }
        full_code = "".join(spans).strip()
        yield{
            "full_code": full_code
        }