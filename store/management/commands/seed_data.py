from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from accounts.models import User
from store.models import Category, Product
from sellers.models import SellerProfile
import io


CATEGORIES = [
    ("Groceries", "bi-basket2-fill", True),
    ("Electronics", "bi-phone", False),
    ("Fashion", "bi-bag-fill", False),
    ("Home & Kitchen", "bi-house-heart-fill", False),
    ("Beauty & Health", "bi-heart-pulse-fill", False),
    ("Toys & Games", "bi-controller", False),
]

PRODUCTS = [
    ("Groceries", "Basmati Rice 5kg", 450, 399, 50, "kg"),
    ("Groceries", "Toor Dal 1kg", 140, None, 100, "kg"),
    ("Groceries", "Sunflower Oil 1L", 180, 165, 80, "l"),
    ("Groceries", "Fresh Tomatoes 1kg", 40, None, 200, "kg"),
    ("Electronics", "Wireless Bluetooth Earbuds", 1999, 1299, 40, "pc"),
    ("Electronics", "Smart LED Bulb 9W", 399, 299, 60, "pc"),
    ("Fashion", "Men's Cotton Casual Shirt", 899, 599, 30, "pc"),
    ("Fashion", "Women's Kurti Set", 1299, 999, 25, "pc"),
    ("Home & Kitchen", "Non-Stick Frying Pan", 799, 649, 35, "pc"),
    ("Beauty & Health", "Herbal Face Wash 100ml", 199, 149, 70, "ml"),
]


class Command(BaseCommand):
    help = "Seed Darshan Mart with demo categories, a demo seller, and demo products."

    def handle(self, *args, **options):
        # demo seller
        seller, created = User.objects.get_or_create(
            username='demo_seller', defaults={'email': 'seller@darshanmart.com', 'role': 'seller'}
        )
        if created:
            seller.set_password('DemoSeller@123')
            seller.save()

        SellerProfile.objects.get_or_create(
            user=seller,
            defaults=dict(
                shop_name="Darshan Mart Official Store",
                shop_description="Official demo store for Darshan Mart.",
                pickup_address="Ragibommanahalli Village, Malavalli Taluk, Mandya",
                pickup_pincode="571430",
                is_approved=True,
            )
        )

        cat_objs = {}
        for name, icon, is_grocery in CATEGORIES:
            cat, _ = Category.objects.get_or_create(name=name, defaults={'icon': icon, 'is_grocery': is_grocery})
            cat_objs[name] = cat

        # 1x1 transparent placeholder pixel so ImageField isn't empty
        pixel = ContentFile(
            bytes.fromhex('89504e470d0a1a0a0000000d494844440000000100000001080600000'
                          '01f15c4890000000a4944415478da6360000002000155'),
            name='placeholder.png'
        )

        for cat_name, pname, price, discount, stock, unit in PRODUCTS:
            if not Product.objects.filter(name=pname).exists():
                p = Product(
                    seller=seller, category=cat_objs[cat_name], name=pname,
                    description=f"High quality {pname} available now on Darshan Mart. Fast delivery guaranteed.",
                    unit=unit, price=price, discount_price=discount, stock=stock,
                    is_featured=True,
                )
                p.thumbnail.save('placeholder.png', pixel, save=False)
                p.save()

        self.stdout.write(self.style.SUCCESS(
            "Seed data created! Demo seller login -> username: demo_seller / password: DemoSeller@123"
        ))
