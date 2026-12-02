"""مولّد تلقائياً — مكتبة engineio لـ APL.

إنجن آي أو.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية engineio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENGINEIO_FUNCS = {
    "إنجن_آي_أو_أساس_سوكيت_أساس_سوكيت": "engineio.base_socket.BaseSocket",
    "إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير": "engineio.base_server.BaseServer",
    "إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_إنشاء_كويوي": "engineio.base_server.BaseServer.create_queue",
    "إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_إنشاء_يفينت": "engineio.base_server.BaseServer.create_event",
    "إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_اسينك_موديس": "engineio.base_server.BaseServer.async_modes",
    "إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_ترانسبورت": "engineio.base_server.BaseServer.transport",
    "إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_جلب_كويوي_يمبتي_استثناء": "engineio.base_server.BaseServer.get_queue_empty_exception",
    "إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_جينيرات_يد": "engineio.base_server.BaseServer.generate_id",
    "إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_عند": "engineio.base_server.BaseServer.on",
    "إنجن_آي_أو_أساس_سيرفير_أساس_سيرفير_يس_اسينسيو_باسيد": "engineio.base_server.BaseServer.is_asyncio_based",
    "إنجن_آي_أو_أساس_كلينت_أساس_كلينت": "engineio.base_client.BaseClient",
    "إنجن_آي_أو_أساس_كلينت_أساس_كلينت_إنشاء_كويوي": "engineio.base_client.BaseClient.create_queue",
    "إنجن_آي_أو_أساس_كلينت_أساس_كلينت_ترانسبورت": "engineio.base_client.BaseClient.transport",
    "إنجن_آي_أو_أساس_كلينت_أساس_كلينت_جلب_كويوي_يمبتي_استثناء": "engineio.base_client.BaseClient.get_queue_empty_exception",
    "إنجن_آي_أو_أساس_كلينت_أساس_كلينت_عند": "engineio.base_client.BaseClient.on",
    "إنجن_آي_أو_أساس_كلينت_أساس_كلينت_يس_اسينسيو_باسيد": "engineio.base_client.BaseClient.is_asyncio_based",
    "إنجن_آي_أو_أساس_كلينت_سيجنال_هاندلير": "engineio.base_client.signal_handler",
    "إنجن_آي_أو_اسينك_دريفيرس_اسجي_ASGI_اب": "engineio.async_drivers.asgi.ASGIApp",
    "إنجن_آي_أو_اسينك_دريفيرس_اسجي_ASGI_اب_سيرف_ستاتيك_ملف": "engineio.async_drivers.asgi.ASGIApp.serve_static_file",
    "إنجن_آي_أو_اسينك_دريفيرس_اسجي_ASGI_اب_ليفيسبان": "engineio.async_drivers.asgi.ASGIApp.lifespan",
    "إنجن_آي_أو_اسينك_دريفيرس_اسجي_ASGI_اب_نوت_فاوند": "engineio.async_drivers.asgi.ASGIApp.not_found",
    "إنجن_آي_أو_اسينك_دريفيرس_اسجي_ترانسلات_ريكويست": "engineio.async_drivers.asgi.translate_request",
    "إنجن_آي_أو_اسينك_دريفيرس_اسجي_ماك_ريسبونس": "engineio.async_drivers.asgi.make_response",
    "إنجن_آي_أو_اسينك_دريفيرس_اسجي_ويب_سوكيت": "engineio.async_drivers.asgi.WebSocket",
    "إنجن_آي_أو_اسينك_دريفيرس_اسجي_ويب_سوكيت_أغلق": "engineio.async_drivers.asgi.WebSocket.close",
    "إنجن_آي_أو_اسينك_دريفيرس_اسجي_ويب_سوكيت_انتظار": "engineio.async_drivers.asgi.WebSocket.wait",
    "إنجن_آي_أو_اسينك_دريفيرس_اسجي_ويب_سوكيت_سيند": "engineio.async_drivers.asgi.WebSocket.send",
    "إنجن_آي_أو_اسينك_دريفيرس_تورنادو_ترانسلات_ريكويست": "engineio.async_drivers.tornado.translate_request",
    "إنجن_آي_أو_اسينك_دريفيرس_تورنادو_جلب_تورنادو_هاندلير": "engineio.async_drivers.tornado.get_tornado_handler",
    "إنجن_آي_أو_اسينك_دريفيرس_تورنادو_ماك_ريسبونس": "engineio.async_drivers.tornado.make_response",
    "إنجن_آي_أو_اسينك_دريفيرس_تورنادو_ويب_سوكيت": "engineio.async_drivers.tornado.WebSocket",
    "إنجن_آي_أو_اسينك_دريفيرس_تورنادو_ويب_سوكيت_أغلق": "engineio.async_drivers.tornado.WebSocket.close",
    "إنجن_آي_أو_اسينك_دريفيرس_تورنادو_ويب_سوكيت_انتظار": "engineio.async_drivers.tornado.WebSocket.wait",
    "إنجن_آي_أو_اسينك_دريفيرس_تورنادو_ويب_سوكيت_سيند": "engineio.async_drivers.tornado.WebSocket.send",
    "إنجن_آي_أو_اسينك_دريفيرس_ثريدينج_دايمون_ثريد": "engineio.async_drivers.threading.DaemonThread",
    "إنجن_آي_أو_اسينك_دريفيرس_سانيك_إنشاء_راوت": "engineio.async_drivers.sanic.create_route",
    "إنجن_آي_أو_اسينك_دريفيرس_سانيك_ترانسلات_ريكويست": "engineio.async_drivers.sanic.translate_request",
    "إنجن_آي_أو_اسينك_دريفيرس_سانيك_ماك_ريسبونس": "engineio.async_drivers.sanic.make_response",
    "إنجن_آي_أو_اسينك_دريفيرس_سانيك_ويب_سوكيت": "engineio.async_drivers.sanic.WebSocket",
    "إنجن_آي_أو_اسينك_دريفيرس_سانيك_ويب_سوكيت_أغلق": "engineio.async_drivers.sanic.WebSocket.close",
    "إنجن_آي_أو_اسينك_دريفيرس_سانيك_ويب_سوكيت_انتظار": "engineio.async_drivers.sanic.WebSocket.wait",
    "إنجن_آي_أو_اسينك_دريفيرس_سانيك_ويب_سوكيت_سيند": "engineio.async_drivers.sanic.WebSocket.send",
    "إنجن_آي_أو_اسينك_دريفيرس_يفينتليت_ويب_سوكيت_WSGI": "engineio.async_drivers.eventlet.WebSocketWSGI",
    "إنجن_آي_أو_اسينك_دريفيرس_يفينتليت_يفينتليت_ثريد": "engineio.async_drivers.eventlet.EventletThread",
    "إنجن_آي_أو_اسينك_دريفيرس_يفينتليت_يفينتليت_ثريد_اربط": "engineio.async_drivers.eventlet.EventletThread.join",
    "إنجن_آي_أو_اسينك_دريفيرس_يفينتليت_يفينتليت_ثريد_بدء": "engineio.async_drivers.eventlet.EventletThread.start",
    "إنجن_آي_أو_اسينك_دريفيرس_يوهتب_إنشاء_راوت": "engineio.async_drivers.aiohttp.create_route",
    "إنجن_آي_أو_اسينك_دريفيرس_يوهتب_ترانسلات_ريكويست": "engineio.async_drivers.aiohttp.translate_request",
    "إنجن_آي_أو_اسينك_دريفيرس_يوهتب_ماك_ريسبونس": "engineio.async_drivers.aiohttp.make_response",
    "إنجن_آي_أو_اسينك_دريفيرس_يوهتب_ويب_سوكيت": "engineio.async_drivers.aiohttp.WebSocket",
    "إنجن_آي_أو_اسينك_دريفيرس_يوهتب_ويب_سوكيت_أغلق": "engineio.async_drivers.aiohttp.WebSocket.close",
    "إنجن_آي_أو_اسينك_دريفيرس_يوهتب_ويب_سوكيت_انتظار": "engineio.async_drivers.aiohttp.WebSocket.wait",
    "إنجن_آي_أو_اسينك_دريفيرس_يوهتب_ويب_سوكيت_سيند": "engineio.async_drivers.aiohttp.WebSocket.send",
    "إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت": "engineio.async_socket.AsyncSocket",
    "إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_أغلق": "engineio.async_socket.AsyncSocket.close",
    "إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_بول": "engineio.async_socket.AsyncSocket.poll",
    "إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_تشيك_بينج_مهلة": "engineio.async_socket.AsyncSocket.check_ping_timeout",
    "إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_ريسيف": "engineio.async_socket.AsyncSocket.receive",
    "إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_ستشيدول_بينج": "engineio.async_socket.AsyncSocket.schedule_ping",
    "إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_سيند": "engineio.async_socket.AsyncSocket.send",
    "إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_هاندل_بوست_ريكويست": "engineio.async_socket.AsyncSocket.handle_post_request",
    "إنجن_آي_أو_اسينك_سوكيت_اسينك_سوكيت_هاندل_جلب_ريكويست": "engineio.async_socket.AsyncSocket.handle_get_request",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير": "engineio.async_server.AsyncServer",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_إنشاء_كويوي": "engineio.async_server.AsyncServer.create_queue",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_إنشاء_يفينت": "engineio.async_server.AsyncServer.create_event",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_اتاتش": "engineio.async_server.AsyncServer.attach",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_اسينك_موديس": "engineio.async_server.AsyncServer.async_modes",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_بدء_باكجراوند_تاسك": "engineio.async_server.AsyncServer.start_background_task",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_جلب_سيسيون": "engineio.async_server.AsyncServer.get_session",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_جلب_كويوي_يمبتي_استثناء": "engineio.async_server.AsyncServer.get_queue_empty_exception",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_ديسكونيكت": "engineio.async_server.AsyncServer.disconnect",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_ساف_سيسيون": "engineio.async_server.AsyncServer.save_session",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_سيسيون": "engineio.async_server.AsyncServer.session",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_سيند": "engineio.async_server.AsyncServer.send",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_سيند_باكيت": "engineio.async_server.AsyncServer.send_packet",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_شوتدون": "engineio.async_server.AsyncServer.shutdown",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_نوم": "engineio.async_server.AsyncServer.sleep",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_هاندل_ريكويست": "engineio.async_server.AsyncServer.handle_request",
    "إنجن_آي_أو_اسينك_سيرفير_اسينك_سيرفير_يس_اسينسيو_باسيد": "engineio.async_server.AsyncServer.is_asyncio_based",
    "إنجن_آي_أو_اسينك_كلينت_اسينك_سيجنال_هاندلير": "engineio.async_client.async_signal_handler",
    "إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت": "engineio.async_client.AsyncClient",
    "إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_إنشاء_كويوي": "engineio.async_client.AsyncClient.create_queue",
    "إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_إنشاء_يفينت": "engineio.async_client.AsyncClient.create_event",
    "إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_انتظار": "engineio.async_client.AsyncClient.wait",
    "إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_بدء_باكجراوند_تاسك": "engineio.async_client.AsyncClient.start_background_task",
    "إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_جلب_كويوي_يمبتي_استثناء": "engineio.async_client.AsyncClient.get_queue_empty_exception",
    "إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_ديسكونيكت": "engineio.async_client.AsyncClient.disconnect",
    "إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_سيند": "engineio.async_client.AsyncClient.send",
    "إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_كونيكت": "engineio.async_client.AsyncClient.connect",
    "إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_نوم": "engineio.async_client.AsyncClient.sleep",
    "إنجن_آي_أو_اسينك_كلينت_اسينك_كلينت_يس_اسينسيو_باسيد": "engineio.async_client.AsyncClient.is_asyncio_based",
    "إنجن_آي_أو_باكيت_باكيت": "engineio.packet.Packet",
    "إنجن_آي_أو_باكيت_باكيت_ديكود": "engineio.packet.Packet.decode",
    "إنجن_آي_أو_باكيت_باكيت_ينكود": "engineio.packet.Packet.encode",
    "إنجن_آي_أو_بيلود_بيلود": "engineio.payload.Payload",
    "إنجن_آي_أو_بيلود_بيلود_ديكود": "engineio.payload.Payload.decode",
    "إنجن_آي_أو_بيلود_بيلود_ينكود": "engineio.payload.Payload.encode",
    "إنجن_آي_أو_جسون_لودس": "engineio.json.loads",
    "إنجن_آي_أو_ستاتيك_فيليس_جلب_ستاتيك_ملف": "engineio.static_files.get_static_file",
    "إنجن_آي_أو_سوكيت_سوكيت": "engineio.socket.Socket",
    "إنجن_آي_أو_سوكيت_سوكيت_أغلق": "engineio.socket.Socket.close",
    "إنجن_آي_أو_سوكيت_سوكيت_بول": "engineio.socket.Socket.poll",
    "إنجن_آي_أو_سوكيت_سوكيت_تشيك_بينج_مهلة": "engineio.socket.Socket.check_ping_timeout",
    "إنجن_آي_أو_سوكيت_سوكيت_ريسيف": "engineio.socket.Socket.receive",
    "إنجن_آي_أو_سوكيت_سوكيت_ستشيدول_بينج": "engineio.socket.Socket.schedule_ping",
    "إنجن_آي_أو_سوكيت_سوكيت_سيند": "engineio.socket.Socket.send",
    "إنجن_آي_أو_سوكيت_سوكيت_هاندل_بوست_ريكويست": "engineio.socket.Socket.handle_post_request",
    "إنجن_آي_أو_سوكيت_سوكيت_هاندل_جلب_ريكويست": "engineio.socket.Socket.handle_get_request",
    "إنجن_آي_أو_سيرفير_سيرفير": "engineio.server.Server",
    "إنجن_آي_أو_سيرفير_سيرفير_بدء_باكجراوند_تاسك": "engineio.server.Server.start_background_task",
    "إنجن_آي_أو_سيرفير_سيرفير_جلب_سيسيون": "engineio.server.Server.get_session",
    "إنجن_آي_أو_سيرفير_سيرفير_ديسكونيكت": "engineio.server.Server.disconnect",
    "إنجن_آي_أو_سيرفير_سيرفير_ساف_سيسيون": "engineio.server.Server.save_session",
    "إنجن_آي_أو_سيرفير_سيرفير_سيسيون": "engineio.server.Server.session",
    "إنجن_آي_أو_سيرفير_سيرفير_سيند": "engineio.server.Server.send",
    "إنجن_آي_أو_سيرفير_سيرفير_سيند_باكيت": "engineio.server.Server.send_packet",
    "إنجن_آي_أو_سيرفير_سيرفير_شوتدون": "engineio.server.Server.shutdown",
    "إنجن_آي_أو_سيرفير_سيرفير_نوم": "engineio.server.Server.sleep",
    "إنجن_آي_أو_سيرفير_سيرفير_هاندل_ريكويست": "engineio.server.Server.handle_request",
    "إنجن_آي_أو_كلينت_كلينت": "engineio.client.Client",
    "إنجن_آي_أو_كلينت_كلينت_إنشاء_كويوي": "engineio.client.Client.create_queue",
    "إنجن_آي_أو_كلينت_كلينت_إنشاء_يفينت": "engineio.client.Client.create_event",
    "إنجن_آي_أو_كلينت_كلينت_انتظار": "engineio.client.Client.wait",
    "إنجن_آي_أو_كلينت_كلينت_بدء_باكجراوند_تاسك": "engineio.client.Client.start_background_task",
    "إنجن_آي_أو_كلينت_كلينت_جلب_كويوي_يمبتي_استثناء": "engineio.client.Client.get_queue_empty_exception",
    "إنجن_آي_أو_كلينت_كلينت_ديسكونيكت": "engineio.client.Client.disconnect",
    "إنجن_آي_أو_كلينت_كلينت_سيند": "engineio.client.Client.send",
    "إنجن_آي_أو_كلينت_كلينت_كونيكت": "engineio.client.Client.connect",
    "إنجن_آي_أو_كلينت_كلينت_نوم": "engineio.client.Client.sleep",
    "إنجن_آي_أو_ميدليوار_WSGI_اب": "engineio.middleware.WSGIApp",
    "إنجن_آي_أو_ميدليوار_WSGI_اب_نوت_فاوند": "engineio.middleware.WSGIApp.not_found",
    "إنجن_آي_أو_ميدليوار_ميدليوار": "engineio.middleware.Middleware",
    "إنجن_آي_أو_يكسيبتيونس_سوكيت_يس_كلوسيد_خطأ": "engineio.exceptions.SocketIsClosedError",
    "إنجن_آي_أو_يكسيبتيونس_كونتينت_تو_لونج_خطأ": "engineio.exceptions.ContentTooLongError",
    "إنجن_آي_أو_يكسيبتيونس_كونيكتيون_خطأ": "engineio.exceptions.ConnectionError",
    "إنجن_آي_أو_يكسيبتيونس_كويوي_يمبتي": "engineio.exceptions.QueueEmpty",
    "إنجن_آي_أو_يكسيبتيونس_ونكنون_باكيت_خطأ": "engineio.exceptions.UnknownPacketError",
    "إنجن_آي_أو_يكسيبتيونس_ينجين_IO_خطأ": "engineio.exceptions.EngineIOError",
}

ENGINEIO_CONSTS = {
    "إنجن_آي_أو_باكيت_CLOSE": "engineio.packet.CLOSE",
    "إنجن_آي_أو_باكيت_NOOP": "engineio.packet.NOOP",
    "إنجن_آي_أو_باكيت_OPEN": "engineio.packet.OPEN",
    "إنجن_آي_أو_باكيت_PING": "engineio.packet.PING",
    "إنجن_آي_أو_باكيت_PONG": "engineio.packet.PONG",
    "إنجن_آي_أو_باكيت_ميساج": "engineio.packet.MESSAGE",
    "إنجن_آي_أو_باكيت_وبجراد": "engineio.packet.UPGRADE",
}

IMPORT_MODULES = ['engineio', 'engineio.async_client', 'engineio.async_drivers.aiohttp', 'engineio.async_drivers.asgi', 'engineio.async_drivers.eventlet', 'engineio.async_drivers.sanic', 'engineio.async_drivers.threading', 'engineio.async_drivers.tornado', 'engineio.async_server', 'engineio.async_socket', 'engineio.base_client', 'engineio.base_server', 'engineio.base_socket', 'engineio.client', 'engineio.exceptions', 'engineio.json', 'engineio.middleware', 'engineio.packet', 'engineio.payload', 'engineio.server', 'engineio.socket', 'engineio.static_files']
IMPORT_CHECK = r"(?<![\w.])(?:engineio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENGINEIO_HELP = [
    "# engineio - إنجن آي أو",
]

_ENGINEIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _engineio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENGINEIO_CONSTS:
        return ENGINEIO_CONSTS[word]
    if word in ENGINEIO_FUNCS:
        return ENGINEIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENGINEIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENGINEIO_TOKEN.sub(_engineio_replace, text)
