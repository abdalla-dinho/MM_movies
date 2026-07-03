from django.contrib import admin
from .models import Movies 
from .models import Series 
from .models import Season 
from .models import Episode 
from .models import Carousel 
from .models import Category 


admin.site.register(Movies)
admin.site.register(Series)
admin.site.register(Season)
admin.site.register(Episode)
admin.site.register(Carousel)
admin.site.register(Category)







# Register your models here.

admin.site.site_header = "Local Movies Admin"
admin.site.site_title = "Local Movies Admin Portal"
# ad