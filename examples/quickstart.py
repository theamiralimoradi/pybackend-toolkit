from pybackend_toolkit.config import Settings
from pybackend_toolkit.pagination import paginate
from pybackend_toolkit.responses import ok

settings = Settings.from_env()
records = [{"id": number} for number in range(1, 8)]
page = paginate(records, page=2, page_size=3)

result = ok({"items": list(page.items), "page": page.page, "total_pages": page.total_pages})
print(settings)
print(result.to_dict())
