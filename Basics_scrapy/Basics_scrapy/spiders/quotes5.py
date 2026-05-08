import scrapy
class Quotes5(scrapy.Spider):
    name = "quotes5"
    start_urls = [
        'http://quotes.toscrape.com/page/1/',
    ]
    def parse(self, response):
        for quote in response.css('div.quote'):
            yield {
                'text': quote.css('span.text::text').get(),
                'author': quote.css('small.author::text').get(),
                'tags': quote.css('div.tags a.tag::text').getall(),
            }
        for href in response.css('ul.pager a::attr(href)'):         
            yield response.follow(href, callback=self.parse)  
        
        '''  we can aslo do this instead of above code
        1. for a in response.css("ul.pager a"):
    yield response.follow(a, callback=self.parse)
    
        2. anchors = response.css("ul.pager a")
yield from response.follow_all(anchors, callback=self.parse)

        3.yield from response.follow_all(css="ul.pager a", callback=self.parse)
        
        '''
        