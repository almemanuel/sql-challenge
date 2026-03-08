from repository import get_product_by_id
from datetime import datetime as dt 
import pprint

produto = get_product_by_id(1)
if produto:
    res = {
        'http_status': 200,
        'datetime': dt.now().strftime("%Y-%m-%d %H:%M:%S"),
        'message': 'Produto encontrado',
        'data': {
            'id': produto.id,
            'name': produto.name,
            'price': produto.price
        }
    }
else:
    res = {
        'http_status': 404,
        'datetime': dt.now().strftime("%Y-%m-%d %H:%M:%S"),
        'message': 'Produto não encontrado',
        'data': None
    }
pprint.pprint(res, sort_dicts=False, indent=2)