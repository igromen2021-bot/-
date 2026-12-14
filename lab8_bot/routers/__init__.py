from routers.catalog import router as catalog_router
from routers.orders import router as orders_router
from routers.start import router as start_router
from routers.support import router as support_router

# Порядок важливий: специфічні роутери йдуть першими, support_router (із fallback) — останнім
all_routers = [
    start_router,
    orders_router,
    catalog_router,
    support_router,
]
