# chat/factories.py
import factory
from factory.django import DjangoModelFactory
from factory.fuzzy import FuzzyDecimal

from .models import Product


class ProductFactory(DjangoModelFactory):
    class Meta:
        model = Product

    name = factory.Faker("word")
    price = FuzzyDecimal(1, 9_999_999, precision=2) 
    description = factory.Faker("paragraph", nb_sentences=3)