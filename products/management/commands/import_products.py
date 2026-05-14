import pandas as pd

from django.core.management.base import BaseCommand

from products.models import Product


class Command(BaseCommand):

    help = 'Import products from CSV'


    def handle(self, *args, **kwargs):

        data = pd.read_csv(
            'products.csv'
        )

        for row in data.iterrows():

            product_data = row[1]

            Product.objects.create(

                title=product_data['title'],

                description=product_data['description'],

                price=product_data['price'],

                stock=product_data['stock']
            )

        self.stdout.write(

            self.style.SUCCESS(
                'Products Imported Successfully'
            )
        )