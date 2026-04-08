from django.db import models
from django_lifecycle import LifecycleModel, hook, AFTER_UPDATE, BEFORE_SAVE


class Food(LifecycleModel):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    is_available = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name

    @hook(BEFORE_SAVE,  when="price",  has_changed=True)
    def update_description(self):
        self.description = f"Son yenilenen qiymet: {self.price} AZN"

