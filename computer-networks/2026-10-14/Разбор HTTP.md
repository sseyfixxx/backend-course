# HTTP-запрос и ответ

HTTP (Hypertext Transfer Protocol) определяет обмен запросами и ответами. HTTPS использует защищённый транспорт с TLS, который обеспечивает конфиденциальность, целостность и проверку подлинности сервера. Клиент инициирует запрос к ресурсу, сервер обрабатывает его и возвращает ответ. Идемпотентность означает одинаковый предполагаемый эффект одного и нескольких идентичных запросов. При этом коды ответа могут различаться.

В примере метод POST обращается к /api/users по HTTP/1.1. Host задаёт узел example.com. Content-Type: application/json объявляет формат тела. Authorization: Bearer передаёт токен доступа. После пустой строки идёт JSON с именем Иван и адресом электронной почты. Content-Length задаёт число байтов и при реальной отправке должен соответствовать кодировке и фактическому телу.

201 Created сообщает о создании ресурса. Location указывает его адрес /api/users/42. Тело ответа содержит представление созданного пользователя, включая назначенный идентификатор 42.

## Примеры запросов
~~~http
GET /api/products HTTP/1.1
Host: example.com


~~~

~~~http
POST /api/products HTTP/1.1
Host: example.com
Content-Type: application/json
Content-Length: 39

{"name":"Ноутбук","price":50000}
~~~

~~~http
DELETE /api/products/7 HTTP/1.1
Host: example.com


~~~

~~~http
PATCH /api/products/3 HTTP/1.1
Host: example.com
Content-Type: application/json
Content-Length: 15

{"price":45000}
~~~
