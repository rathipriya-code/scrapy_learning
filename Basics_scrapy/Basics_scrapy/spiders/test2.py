import scrapy
class Test2(scrapy.Spider):
    name = "test2"
    start_urls = ['https://docs.scrapy.org/en/latest/intro/tutorial.html']
    def parse(self, response):
        for p in response.css("p"):
            yield{
                "paragragh": "".join(p.css("::text").getall()).strip(),
                "links": p.css("a::attr(href)").getall(),
                "spans": p.css("span::text").getall()
            }