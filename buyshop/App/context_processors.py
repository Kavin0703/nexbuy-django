
# 20 clip >> django context processors :

from App.models import Category

def menu_links(request):
    links = Category.objects.all()
    return dict(links=links)