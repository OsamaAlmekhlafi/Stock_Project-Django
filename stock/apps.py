from django.apps import AppConfig
from suit.apps import DjangoSuitConfig


class StockConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'stock'

class SuitConfig(DjangoSuitConfig):
    layout = 'horizontal'