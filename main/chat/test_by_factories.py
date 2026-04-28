from decimal import Decimal
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.test import TestCase
from chat.factories import ProductFactory
from chat.models import Product
import pdb

class ProductFactoryTests(TestCase):
    def test_create(self):
        p = ProductFactory.create()
        pdb.set_trace()
        self.assertTrue(p.pk)
        self.assertGreater(p.price, Decimal("0"))

    def test_batch(self):
        ProductFactory.create_batch(3)
        self.assertEqual(Product.objects.count(), 3)

    def test_clean_rejects_negative(self):
        p = ProductFactory.build(price=Decimal("-2.00"))
        with self.assertRaises(ValidationError):
            p.full_clean()

    def test_db_constraint_rejects_negative(self):
        with self.assertRaises(IntegrityError):
            Product.objects.create(
                name="bad",
                price=Decimal("-0.01"),
                description="nope",
            )
