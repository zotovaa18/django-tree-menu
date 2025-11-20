from django import template
from django.urls import reverse, NoReverseMatch
from menus.models import Menu, MenuItem

register = template.Library()


@register.inclusion_tag("menu/menu.html", takes_context=True)
def draw_menu(context, menu_name):
    request = context["request"]
    current_path = request.path

    menu = Menu.objects.filter(name=menu_name).first()
    if not menu:
        return {"menus": None}

    # Загружаем ВСЕ пункты одного меню за 1 SQL-запрос
    items = list(menu.items.select_related("parent"))

    active_item_id = None
    for item in items:
        if item.get_url() == current_path:
            active_item_id = item.id
            break

    tree = {}
    for item in items:
        tree.setdefault(item.parent_id, [])
        tree[item.parent_id].append(item)

    expanded = set()
    cur = active_item_id
    lookup = {item.id: item for item in items}

    while cur:
        expanded.add(cur)
        parent = lookup[cur].parent_id
        cur = parent

    return {
        "menus": menu,
        "tree": tree,
        "active_item_id": active_item_id,
        "expanded": expanded,
    }


@register.filter
def dict_get(value, key):
    return value.get(key)
