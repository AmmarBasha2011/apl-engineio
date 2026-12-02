# مكتبة engineio للغة APL

إنجن آي أو. كلمات عربية للغة APL تلف حزمة Python الحقيقية `engineio`.

## التثبيت

```
عمار مكتبة تحميل engineio
```

أو من داخل مشروعك:

```apl
استورد engineio
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `engineio`، فلازم تكون متسطبة:

```
pip install python-engineio
```

## الكلمات اللي بتضيفها

**145 عنصراً عربياً** (الدوال: 138، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `إنجن_آي_أو_أساس_سوكيت_أساس_سوكيت` | `engineio.base_socket.BaseSocket` | دالة |
| `إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير` | `engineio.base_server.BaseServer` | دالة |
| `إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_إنشاء_كويوي` | `engineio.base_server.BaseServer.create_queue` | دالة |
| `إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_إنشاء_يفينت` | `engineio.base_server.BaseServer.create_event` | دالة |
| `إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_اسينك_موديس` | `engineio.base_server.BaseServer.async_modes` | دالة |
| `إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_ترانسبورت` | `engineio.base_server.BaseServer.transport` | دالة |
| `إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_جلب_كويوي_يمبتي_استثناء` | `engineio.base_server.BaseServer.get_queue_empty_exception` | دالة |
| `إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_جينيرات_يد` | `engineio.base_server.BaseServer.generate_id` | دالة |
| `إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_عند` | `engineio.base_server.BaseServer.on` | دالة |
| `إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_يس_اسينسيو_باسيد` | `engineio.base_server.BaseServer.is_asyncio_based` | دالة |
| `إنجن_آي_أو_أساس_كلينت_أساس_كلينت` | `engineio.base_client.BaseClient` | دالة |
| `إنجن_آي_أو_أساس_كلينت_أساس_كلينت_إنشاء_كويوي` | `engineio.base_client.BaseClient.create_queue` | دالة |
| `إنجن_آي_أو_أساس_كلينت_أساس_كلينت_ترانسبورت` | `engineio.base_client.BaseClient.transport` | دالة |
| `إنجن_آي_أو_أساس_كلينت_أساس_كلينت_جلب_كويوي_يمبتي_استثناء` | `engineio.base_client.BaseClient.get_queue_empty_exception` | دالة |
| `إنجن_آي_أو_أساس_كلينت_أساس_كلينت_عند` | `engineio.base_client.BaseClient.on` | دالة |
| `إنجن_آي_أو_أساس_كلينت_أساس_كلينت_يس_اسينسيو_باسيد` | `engineio.base_client.BaseClient.is_asyncio_based` | دالة |
| `إنجن_آي_أو_أساس_كلينت_سيجنال_هاندلير` | `engineio.base_client.signal_handler` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_اسجي_ASGI_اب` | `engineio.async_drivers.asgi.ASGIApp` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_اسجي_ASGI_اب_سيرف_ستاتيك_ملف` | `engineio.async_drivers.asgi.ASGIApp.serve_static_file` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_اسجي_ASGI_اب_ليفيسبان` | `engineio.async_drivers.asgi.ASGIApp.lifespan` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_اسجي_ASGI_اب_نوت_فاوند` | `engineio.async_drivers.asgi.ASGIApp.not_found` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_اسجي_ترانسلات_ريكويست` | `engineio.async_drivers.asgi.translate_request` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_اسجي_ماك_ريسبونس` | `engineio.async_drivers.asgi.make_response` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_اسجي_ويب_سوكيت` | `engineio.async_drivers.asgi.WebSocket` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_اسجي_ويب_سوكيت_أغلق` | `engineio.async_drivers.asgi.WebSocket.close` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_اسجي_ويب_سوكيت_انتظار` | `engineio.async_drivers.asgi.WebSocket.wait` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_اسجي_ويب_سوكيت_سيند` | `engineio.async_drivers.asgi.WebSocket.send` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_تورنادو_ترانسلات_ريكويست` | `engineio.async_drivers.tornado.translate_request` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_تورنادو_جلب_تورنادو_هاندلير` | `engineio.async_drivers.tornado.get_tornado_handler` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_تورنادو_ماك_ريسبونس` | `engineio.async_drivers.tornado.make_response` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_تورنادو_ويب_سوكيت` | `engineio.async_drivers.tornado.WebSocket` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_تورنادو_ويب_سوكيت_أغلق` | `engineio.async_drivers.tornado.WebSocket.close` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_تورنادو_ويب_سوكيت_انتظار` | `engineio.async_drivers.tornado.WebSocket.wait` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_تورنادو_ويب_سوكيت_سيند` | `engineio.async_drivers.tornado.WebSocket.send` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_ثريدينج_دايمون_ثريد` | `engineio.async_drivers.threading.DaemonThread` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_سانيك_إنشاء_راوت` | `engineio.async_drivers.sanic.create_route` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_سانيك_ترانسلات_ريكويست` | `engineio.async_drivers.sanic.translate_request` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_سانيك_ماك_ريسبونس` | `engineio.async_drivers.sanic.make_response` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_سانيك_ويب_سوكيت` | `engineio.async_drivers.sanic.WebSocket` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_سانيك_ويب_سوكيت_أغلق` | `engineio.async_drivers.sanic.WebSocket.close` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_سانيك_ويب_سوكيت_انتظار` | `engineio.async_drivers.sanic.WebSocket.wait` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_سانيك_ويب_سوكيت_سيند` | `engineio.async_drivers.sanic.WebSocket.send` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_يفينتليت_ويب_سوكيت_WSGI` | `engineio.async_drivers.eventlet.WebSocketWSGI` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_يفينتليت_يفينتليت_ثريد` | `engineio.async_drivers.eventlet.EventletThread` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_يفينتليت_يفينتليت_ثريد_اربط` | `engineio.async_drivers.eventlet.EventletThread.join` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_يفينتليت_يفينتليت_ثريد_بدء` | `engineio.async_drivers.eventlet.EventletThread.start` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_يوهتب_إنشاء_راوت` | `engineio.async_drivers.aiohttp.create_route` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_يوهتب_ترانسلات_ريكويست` | `engineio.async_drivers.aiohttp.translate_request` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_يوهتب_ماك_ريسبونس` | `engineio.async_drivers.aiohttp.make_response` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_يوهتب_ويب_سوكيت` | `engineio.async_drivers.aiohttp.WebSocket` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_يوهتب_ويب_سوكيت_أغلق` | `engineio.async_drivers.aiohttp.WebSocket.close` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_يوهتب_ويب_سوكيت_انتظار` | `engineio.async_drivers.aiohttp.WebSocket.wait` | دالة |
| `إنجن_آي_أو_اسينك_دريفيرس_يوهتب_ويب_سوكيت_سيند` | `engineio.async_drivers.aiohttp.WebSocket.send` | دالة |
| `إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت` | `engineio.async_socket.AsyncSocket` | دالة |
| `إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_أغلق` | `engineio.async_socket.AsyncSocket.close` | دالة |
| `إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_بول` | `engineio.async_socket.AsyncSocket.poll` | دالة |
| `إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_تشيك_بينج_مهلة` | `engineio.async_socket.AsyncSocket.check_ping_timeout` | دالة |
| `إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_ريسيف` | `engineio.async_socket.AsyncSocket.receive` | دالة |
| `إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_ستشيدول_بينج` | `engineio.async_socket.AsyncSocket.schedule_ping` | دالة |
| `إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_سيند` | `engineio.async_socket.AsyncSocket.send` | دالة |
| `إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_هاندل_بوست_ريكويست` | `engineio.async_socket.AsyncSocket.handle_post_request` | دالة |
| `إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_هاندل_جلب_ريكويست` | `engineio.async_socket.AsyncSocket.handle_get_request` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير` | `engineio.async_server.AsyncServer` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_إنشاء_كويوي` | `engineio.async_server.AsyncServer.create_queue` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_إنشاء_يفينت` | `engineio.async_server.AsyncServer.create_event` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_اتاتش` | `engineio.async_server.AsyncServer.attach` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_اسينك_موديس` | `engineio.async_server.AsyncServer.async_modes` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_بدء_باكجراوند_تاسك` | `engineio.async_server.AsyncServer.start_background_task` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_جلب_سيسيون` | `engineio.async_server.AsyncServer.get_session` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_جلب_كويوي_يمبتي_استثناء` | `engineio.async_server.AsyncServer.get_queue_empty_exception` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_ديسكونيكت` | `engineio.async_server.AsyncServer.disconnect` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_ساف_سيسيون` | `engineio.async_server.AsyncServer.save_session` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_سيسيون` | `engineio.async_server.AsyncServer.session` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_سيند` | `engineio.async_server.AsyncServer.send` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_سيند_باكيت` | `engineio.async_server.AsyncServer.send_packet` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_شوتدون` | `engineio.async_server.AsyncServer.shutdown` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_نوم` | `engineio.async_server.AsyncServer.sleep` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_هاندل_ريكويست` | `engineio.async_server.AsyncServer.handle_request` | دالة |
| `إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_يس_اسينسيو_باسيد` | `engineio.async_server.AsyncServer.is_asyncio_based` | دالة |
| `إنجن_آي_أو_اسينك_كلينت_اسينك_سيجنال_هاندلير` | `engineio.async_client.async_signal_handler` | دالة |
| `إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت` | `engineio.async_client.AsyncClient` | دالة |
| `إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_إنشاء_كويوي` | `engineio.async_client.AsyncClient.create_queue` | دالة |
| `إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_إنشاء_يفينت` | `engineio.async_client.AsyncClient.create_event` | دالة |
| `إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_انتظار` | `engineio.async_client.AsyncClient.wait` | دالة |
| `إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_بدء_باكجراوند_تاسك` | `engineio.async_client.AsyncClient.start_background_task` | دالة |
| `إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_جلب_كويوي_يمبتي_استثناء` | `engineio.async_client.AsyncClient.get_queue_empty_exception` | دالة |
| `إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_ديسكونيكت` | `engineio.async_client.AsyncClient.disconnect` | دالة |
| `إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_سيند` | `engineio.async_client.AsyncClient.send` | دالة |
| `إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_كونيكت` | `engineio.async_client.AsyncClient.connect` | دالة |
| `إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_نوم` | `engineio.async_client.AsyncClient.sleep` | دالة |
| `إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_يس_اسينسيو_باسيد` | `engineio.async_client.AsyncClient.is_asyncio_based` | دالة |
| `إنجن_آي_أو_باكيت_باكيت` | `engineio.packet.Packet` | دالة |
| `إنجن_آي_أو_باكيت_باكيت_ديكود` | `engineio.packet.Packet.decode` | دالة |
| `إنجن_آي_أو_باكيت_باكيت_ينكود` | `engineio.packet.Packet.encode` | دالة |
| `إنجن_آي_أو_بيلود_بيلود` | `engineio.payload.Payload` | دالة |
| `إنجن_آي_أو_بيلود_بيلود_ديكود` | `engineio.payload.Payload.decode` | دالة |
| `إنجن_آي_أو_بيلود_بيلود_ينكود` | `engineio.payload.Payload.encode` | دالة |
| `إنجن_آي_أو_جسون_لودس` | `engineio.json.loads` | دالة |
| `إنجن_آي_أو_ستاتيك_فيليس_جلب_ستاتيك_ملف` | `engineio.static_files.get_static_file` | دالة |
| `إنجن_آي_أو_سوكيت_سوكيت` | `engineio.socket.Socket` | دالة |
| `إنجن_آي_أو_سوكيت_سوكيت_أغلق` | `engineio.socket.Socket.close` | دالة |
| `إنجن_آي_أو_سوكيت_سوكيت_بول` | `engineio.socket.Socket.poll` | دالة |
| `إنجن_آي_أو_سوكيت_سوكيت_تشيك_بينج_مهلة` | `engineio.socket.Socket.check_ping_timeout` | دالة |
| `إنجن_آي_أو_سوكيت_سوكيت_ريسيف` | `engineio.socket.Socket.receive` | دالة |
| `إنجن_آي_أو_سوكيت_سوكيت_ستشيدول_بينج` | `engineio.socket.Socket.schedule_ping` | دالة |
| `إنجن_آي_أو_سوكيت_سوكيت_سيند` | `engineio.socket.Socket.send` | دالة |
| `إنجن_آي_أو_سوكيت_سوكيت_هاندل_بوست_ريكويست` | `engineio.socket.Socket.handle_post_request` | دالة |
| `إنجن_آي_أو_سوكيت_سوكيت_هاندل_جلب_ريكويست` | `engineio.socket.Socket.handle_get_request` | دالة |
| `إنجن_آي_أو_سيرفير_سيرفير` | `engineio.server.Server` | دالة |
| `إنجن_آي_أو_سيرفير_سيرفير_بدء_باكجراوند_تاسك` | `engineio.server.Server.start_background_task` | دالة |
| `إنجن_آي_أو_سيرفير_سيرفير_جلب_سيسيون` | `engineio.server.Server.get_session` | دالة |
| `إنجن_آي_أو_سيرفير_سيرفير_ديسكونيكت` | `engineio.server.Server.disconnect` | دالة |
| `إنجن_آي_أو_سيرفير_سيرفير_ساف_سيسيون` | `engineio.server.Server.save_session` | دالة |
| `إنجن_آي_أو_سيرفير_سيرفير_سيسيون` | `engineio.server.Server.session` | دالة |
| `إنجن_آي_أو_سيرفير_سيرفير_سيند` | `engineio.server.Server.send` | دالة |
| `إنجن_آي_أو_سيرفير_سيرفير_سيند_باكيت` | `engineio.server.Server.send_packet` | دالة |
| `إنجن_آي_أو_سيرفير_سيرفير_شوتدون` | `engineio.server.Server.shutdown` | دالة |
| `إنجن_آي_أو_سيرفير_سيرفير_نوم` | `engineio.server.Server.sleep` | دالة |
| `إنجن_آي_أو_سيرفير_سيرفير_هاندل_ريكويست` | `engineio.server.Server.handle_request` | دالة |
| `إنجن_آي_أو_كلينت_كلينت` | `engineio.client.Client` | دالة |
| `إنجن_آي_أو_كلينت_كلينت_إنشاء_كويوي` | `engineio.client.Client.create_queue` | دالة |
| `إنجن_آي_أو_كلينت_كلينت_إنشاء_يفينت` | `engineio.client.Client.create_event` | دالة |
| `إنجن_آي_أو_كلينت_كلينت_انتظار` | `engineio.client.Client.wait` | دالة |
| `إنجن_آي_أو_كلينت_كلينت_بدء_باكجراوند_تاسك` | `engineio.client.Client.start_background_task` | دالة |
| `إنجن_آي_أو_كلينت_كلينت_جلب_كويوي_يمبتي_استثناء` | `engineio.client.Client.get_queue_empty_exception` | دالة |
| `إنجن_آي_أو_كلينت_كلينت_ديسكونيكت` | `engineio.client.Client.disconnect` | دالة |
| `إنجن_آي_أو_كلينت_كلينت_سيند` | `engineio.client.Client.send` | دالة |
| `إنجن_آي_أو_كلينت_كلينت_كونيكت` | `engineio.client.Client.connect` | دالة |
| `إنجن_آي_أو_كلينت_كلينت_نوم` | `engineio.client.Client.sleep` | دالة |
| `إنجن_آي_أو_ميدليوار_WSGI_اب` | `engineio.middleware.WSGIApp` | دالة |
| `إنجن_آي_أو_ميدليوار_WSGI_اب_نوت_فاوند` | `engineio.middleware.WSGIApp.not_found` | دالة |
| `إنجن_آي_أو_ميدليوار_ميدليوار` | `engineio.middleware.Middleware` | دالة |
| `إنجن_آي_أو_يكسيبتيونس_سوكيت_يس_كلوسيد_خطأ` | `engineio.exceptions.SocketIsClosedError` | دالة |
| `إنجن_آي_أو_يكسيبتيونس_كونتينت_تو_لونج_خطأ` | `engineio.exceptions.ContentTooLongError` | دالة |
| `إنجن_آي_أو_يكسيبتيونس_كونيكتيون_خطأ` | `engineio.exceptions.ConnectionError` | دالة |
| `إنجن_آي_أو_يكسيبتيونس_كويوي_يمبتي` | `engineio.exceptions.QueueEmpty` | دالة |
| `إنجن_آي_أو_يكسيبتيونس_ونكنون_باكيت_خطأ` | `engineio.exceptions.UnknownPacketError` | دالة |
| `إنجن_آي_أو_يكسيبتيونس_ينجين_IO_خطأ` | `engineio.exceptions.EngineIOError` | دالة |
| `إنجن_آي_أو_باكيت_CLOSE` | `engineio.packet.CLOSE` | ثابت |
| `إنجن_آي_أو_باكيت_NOOP` | `engineio.packet.NOOP` | ثابت |
| `إنجن_آي_أو_باكيت_OPEN` | `engineio.packet.OPEN` | ثابت |
| `إنجن_آي_أو_باكيت_PING` | `engineio.packet.PING` | ثابت |
| `إنجن_آي_أو_باكيت_PONG` | `engineio.packet.PONG` | ثابت |
| `إنجن_آي_أو_باكيت_ميساج` | `engineio.packet.MESSAGE` | ثابت |
| `إنجن_آي_أو_باكيت_وبجراد` | `engineio.packet.UPGRADE` | ثابت |
