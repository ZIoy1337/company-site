# Сайт про компанію «Нова пошта»

Навчальний проєкт на Django (не є офіційним сайтом компанії).

Додатки: `main` (головна, про компанію, контакти) та `company` (новини, керівництво).
FBV: `home`, `about`, `news_list`, `catalog`, `news_extra`. CBV: `ContactsView` (get), `ManagementView` (dispatch, get).

Каталог: клас `Product` у `company/views.py`, картка товару в часткому шаблоні `includes/product_card.html`, зображення в `static/img`.

## Запуск
    pip install -r requirements.txt
    python manage.py runserver

## Скріншоти
![home](screenshots/home.png)
![news](screenshots/news.png)
![catalog](screenshots/catalog.png)
![404](screenshots/404.png)
![news 404](screenshots/news_404.png)
![management](screenshots/management.png)
![about](screenshots/about.png)
![contacts](screenshots/contacts.png)
