import os
import tornado.ioloop
import tornado.web
import json
from instock.data.stock_data import IndianStockData
from instock.indicators.technical_indicators import TechnicalIndicators
from instock.strategy.strategies import TradingStrategies

class MainHandler(tornado.web.RequestHandler):
    def get(self):
        self.render("index.html", title="Indian Stock System")

class NSEHandler(tornado.web.RequestHandler):
    def get(self):
        self.render("nse.html", title="NSE Stock Data")

class BSEHandler(tornado.web.RequestHandler):
    def get(self):
        self.render("bse.html", title="BSE Stock Data")

class StockDataHandler(tornado.web.RequestHandler):
    def get(self):
        symbol = self.get_argument('symbol', 'RELIANCE')
        exchange = self.get_argument('exchange', 'NSE')
        period = self.get_argument('period', '1mo')
        fetcher = IndianStockData()
        df = fetcher.get_stock_data(symbol, exchange, period)
        if df is not None:
            df = TechnicalIndicators.calculate_all_indicators(df)
            data = df.to_dict('records')
            self.write(json.dumps(data, default=str))
        else:
            self.write(json.dumps({'error': 'No data found'}))

class StockInfoHandler(tornado.web.RequestHandler):
    def get(self):
        symbol = self.get_argument('symbol', 'RELIANCE')
        exchange = self.get_argument('exchange', 'NSE')
        fetcher = IndianStockData()
        info = fetcher.get_stock_info(symbol, exchange)
        if info:
            self.write(json.dumps(info))
        else:
            self.write(json.dumps({'error': 'No info found'}))

def make_app():
    settings = {
        "template_path": os.path.join(os.path.dirname(__file__), "templates"),
        "static_path": os.path.join(os.path.dirname(__file__), "static"),
        "debug": True,
    }
    return tornado.web.Application([
        (r"/", MainHandler),
        (r"/nse", NSEHandler),
        (r"/bse", BSEHandler),
        (r"/api/stock/data", StockDataHandler),
        (r"/api/stock/info", StockInfoHandler),
    ], **settings)

if __name__ == "__main__":
    app = make_app()
    app.listen(9988)
    print("Server started on http://localhost:9988")
    tornado.ioloop.IOLoop.current().start()